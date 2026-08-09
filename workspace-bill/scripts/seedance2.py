#!/usr/bin/env python3
"""
Seedance 2.0 - Spoof CORS OPTIONS response so browser sends the POST,
then route.fetch() executes the real POST using Chrome's network stack.
Usage: python3 seedance2.py --prompt "..." --output "/path/to/output.mp4" [--duration 8] [--aspect_ratio 9:16]
Prints: output file path on success, or "FAILED: reason" on error
"""

import argparse
import sys
import time
import os
import re
import json
import requests
from playwright.sync_api import sync_playwright

HOME_URL = "https://higgsfield.ai"
AI_VIDEO_URL = "https://higgsfield.ai/ai/video?model=seedance_2_0"
PROFILE_DIR = "/home/badman/.openclaw/browser-profile"
FNF_API_BASE = "https://fnf.higgsfield.ai"
CDN_HOST = "cdn.higgsfield.ai"
MAX_WAIT_SECONDS = 1800
# History thumbnails fire CDN requests within 5-10s of Generate click.
# Real videos take 2-5 minutes. Never use CDN URLs in the fallback until
# this many seconds have passed — prevents grabbing a history thumbnail.
CDN_MIN_WAIT = 120

CHROME_VERSION = "145.0.7632.6"
CHROME_MAJOR = "145"

STEALTH_SCRIPT = f"""
Object.defineProperty(navigator, 'webdriver', {{get: () => undefined}});
Object.defineProperty(navigator, 'plugins', {{get: () => [1,2,3,4,5]}});
Object.defineProperty(navigator, 'languages', {{get: () => ['en-US', 'en']}});
window.chrome = {{runtime: {{}}}};
Object.defineProperty(navigator, 'userAgentData', {{
  get: () => ({{
    brands: [
      {{brand: 'Google Chrome', version: '{CHROME_MAJOR}'}},
      {{brand: 'Chromium', version: '{CHROME_MAJOR}'}},
      {{brand: 'Not/A)Brand', version: '8'}},
    ],
    mobile: false,
    platform: 'Linux',
    getHighEntropyValues: () => Promise.resolve({{
      platform: 'Linux',
      platformVersion: '6.5.0',
      architecture: 'x86',
      bitness: '64',
      model: '',
      uaFullVersion: '{CHROME_VERSION}',
      fullVersionList: [
        {{brand: 'Google Chrome', version: '{CHROME_VERSION}'}},
        {{brand: 'Chromium', version: '{CHROME_VERSION}'}},
        {{brand: 'Not/A)Brand', version: '8.0.0.0'}},
      ],
    }}),
  }}),
}});
"""


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def is_logged_in(page):
    try:
        # Poll up to 15s for a definitive signal — Clerk auth SDK loads async
        for _ in range(15):
            time.sleep(1)
            login_el = page.query_selector("text=Login")
            if login_el and login_el.is_visible():
                return False
            # FNF /user endpoint responding means session is live
            if page.query_selector('[data-testid="user-button"], [aria-label*="user" i], [aria-label*="account" i]'):
                return True
        # No Login button appeared — assume logged in
        return True
    except Exception:
        return False


def download_video(url, output_path):
    r = requests.get(url, stream=True, timeout=120)
    r.raise_for_status()
    with open(output_path, "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)
    size = os.path.getsize(output_path)
    if size < 102400:
        os.remove(output_path)
        return False, f"File too small ({size} bytes)"
    return True, size


def run(prompt, output_path, duration, aspect_ratio):
    if not os.path.exists(PROFILE_DIR):
        print(f"FAILED: Browser profile not found at {PROFILE_DIR} — run get_cookies.py first")
        sys.exit(1)

    # Clear stale Chrome lock files so launch_persistent_context doesn't crash
    for lock_file in ["SingletonLock", "SingletonSocket", "SingletonCookie"]:
        lock_path = os.path.join(PROFILE_DIR, lock_file)
        try:
            os.remove(lock_path)
            log(f"Removed stale lock: {lock_path}")
        except FileNotFoundError:
            pass

    # Ensure DISPLAY and XAUTHORITY are set so Chrome can connect to the X display
    # openclaw agent exec subprocesses don't inherit these from the session
    if not os.environ.get("DISPLAY"):
        os.environ["DISPLAY"] = ":1"
        log("Set DISPLAY=:1")
    if "XAUTHORITY" not in os.environ:
        gdm_xauth = "/run/user/1000/gdm/Xauthority"
        if os.path.exists(gdm_xauth):
            os.environ["XAUTHORITY"] = gdm_xauth
            log(f"Set XAUTHORITY={gdm_xauth}")

    captured_token = [None]
    captured_job_resp = [None]   # Set when seedance POST returns JSON job response
    captured_submitted = [False] # Set on non-JSON 200 "OK" (job queued, retry pending)
    captured_error = [None]      # Set ONLY when seedance POST fails definitively
    job_completed_flag = [False] # Set when page's own status poll returns "completed"
    datadome_challenge_done = [False]  # Set after we inject CORS on 403 rt:c
    datadome_retried = [False]         # Guard: only auto-retry Generate click once
    user_authenticated = [False]       # Set when FNF /user returns 200 — reliable auth signal

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=False,
            args=[
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-blink-features=AutomationControlled",
                "--enable-features=NetworkService,NetworkServiceInProcess",
                "--window-size=1280,900",
            ],
            viewport={"width": 1280, "height": 900},
            user_agent=f"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{CHROME_VERSION} Safari/537.36",
        )
        page = context.new_page()
        context.add_init_script(STEALTH_SCRIPT)

        # Match sec-ch-ua to actual Chromium version so TLS fingerprint and headers agree
        context.set_extra_http_headers({
            "sec-ch-ua": f'"Google Chrome";v="{CHROME_MAJOR}", "Chromium";v="{CHROME_MAJOR}", "Not/A)Brand";v="8"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Linux"',
            "accept-language": "en-US,en;q=0.9",
        })

        # Intercept token from any FNF request; always update to keep freshest token
        def handle_request(request):
            if "fnf.higgsfield.ai" in request.url:
                log(f"FNF request: {request.method} {request.url}")
                auth = request.headers.get("authorization", "")
                if auth.startswith("Bearer "):
                    captured_token[0] = auth[7:]  # always update — keep the freshest

        page.on("request", handle_request)

        captured_post_body = [None]

        # CDP: response-stage interception ONLY on the Seedance endpoint.
        # No request-stage interception — the POST goes through the browser natively
        # (preserves HTTP/2 fingerprint so Cloudflare passes).
        # When DataDome returns 403 rt:'c', we inject CORS headers before the response
        # reaches page JS, so DataDome SDK can read the challenge body, refresh its
        # cookie, and transparently retry the request.
        # 200 responses are also captured here (before page.on("response") can block
        # on response.body() while the response is still held by CDP).
        cdp = context.new_cdp_session(page)
        try:
            cdp.send("Fetch.enable", {
                "patterns": [
                    {"urlPattern": "*fnf.higgsfield.ai/jobs/v2/seedance_2_0*",
                     "requestStage": "Response"},
                ]
            })
            log("CDP: response-stage interception enabled (no request-stage)")
        except Exception as e:
            log(f"CDP Fetch.enable error: {e}")

        def handle_cdp_paused(event):
            request_id = event.get("requestId")
            if not request_id or "responseStatusCode" not in event:
                try:
                    cdp.send("Fetch.continueRequest", {"requestId": request_id})
                except Exception:
                    pass
                return

            status = event["responseStatusCode"]
            resp_headers = list(event.get("responseHeaders", []))
            req_url = event.get("request", {}).get("url", "")
            log(f"CDP ← {status} {req_url}")

            body_str = ""
            try:
                br = cdp.send("Fetch.getResponseBody", {"requestId": request_id})
                raw = br.get("body", "")
                if br.get("base64Encoded"):
                    import base64 as _b64
                    raw = _b64.b64decode(raw).decode("utf-8", errors="replace")
                body_str = raw
                log(f"CDP body({status}): {body_str[:200]}")
            except Exception as e:
                log(f"CDP getResponseBody: {e}")

            def _continue(headers=None):
                try:
                    if headers is not None:
                        cdp.send("Fetch.continueResponse", {
                            "requestId": request_id,
                            "responseCode": status,
                            "responseHeaders": headers,
                        })
                    else:
                        cdp.send("Fetch.continueResponse", {"requestId": request_id})
                except Exception as e:
                    log(f"CDP continueResponse error: {e}")
                    try:
                        cdp.send("Fetch.continueRequest", {"requestId": request_id})
                    except Exception:
                        pass

            if status in [200, 201, 202]:
                try:
                    captured_job_resp[0] = json.loads(body_str)
                    log("CDP: job response captured (JSON)")
                except Exception:
                    log(f"CDP: non-JSON 200 body={body_str[:40]!r} — waiting for DataDome SDK retry with real JSON")
                    captured_submitted[0] = True  # keep wait loop open for the real JSON response
                _continue()
                return

            if status in [400, 401, 403, 407]:
                is_dd = "rt':'c'" in body_str or '"rt":"c"' in body_str
                if is_dd:
                    log("CDP: DataDome rt:c — injecting CORS so SDK can handle challenge")
                    patched = [h for h in resp_headers if h["name"].lower() not in
                               ("access-control-allow-origin", "access-control-allow-credentials",
                                "access-control-expose-headers")]
                    patched += [
                        {"name": "access-control-allow-origin",      "value": "https://higgsfield.ai"},
                        {"name": "access-control-allow-credentials", "value": "true"},
                        {"name": "access-control-expose-headers",    "value": "*"},
                    ]
                    _continue(patched)
                    datadome_challenge_done[0] = True
                else:
                    captured_error[0] = f"HTTP {status}: {body_str[:100]}"
                    _continue()
                return

            _continue()

        cdp.on("Fetch.requestPaused", handle_cdp_paused)

        # CDN URL collector.
        # Also scans ALL FNF API response bodies for CDN URLs — when the page's
        # WebSocket/polling receives a completed job, it updates the DOM from a
        # FNF response that contains the CDN URL.
        caught_cdn_urls = []

        # Capture WebSocket frames — job completion often pushed via WS, not HTTP polling
        def handle_ws(ws):
            log(f"WebSocket: {ws.url}")
            def on_frame(payload):
                if CDN_HOST in payload or "cdn.higgsfield" in payload:
                    log(f"WS frame with CDN: {payload[:300]}")
                    matches = re.findall(r'https://cdn\.higgsfield\.ai/[^\s"\'<>]+\.mp4', payload)
                    for m in matches:
                        if m not in caught_cdn_urls:
                            caught_cdn_urls.append(m)
                            log(f"CDN URL from WebSocket: {m}")
                elif "completed" in payload.lower() or "done" in payload.lower() or "success" in payload.lower():
                    log(f"WS completion frame: {payload[:200]}")
            ws.on("framereceived", lambda f: on_frame(f.get("payload", "") if isinstance(f, dict) else str(f)))
        page.on("websocket", handle_ws)

        def handle_response(response):
            url = response.url
            if ".mp4" in url and response.status in [200, 206] and ("higgsfield" in url or "cloudfront" in url):
                caught_cdn_urls.append(url)
                log(f"CDN video: {url}")
            elif "fnf.higgsfield.ai" in url and response.status == 200:
                try:
                    try:
                        body_bytes = response.body()
                    except Exception:
                        return
                    body_text = body_bytes.decode("utf-8", errors="replace")
                    if url.rstrip("/").endswith("/user") and body_text.strip().startswith("{"):
                        user_authenticated[0] = True
                        log("FNF /user 200 — session confirmed authenticated")
                    if "/jobs/" in url and "/status" in url:
                        log(f"Job status response: {body_text[:300]}")
                        try:
                            sd = json.loads(body_text)
                            if sd.get("status") in ["completed", "done", "success", "finished", "succeeded"]:
                                log("Job COMPLETED — watching for follow-up CDN request")
                                job_completed_flag[0] = True
                        except Exception:
                            pass
                    body_norm = body_text.replace('\\/', '/')
                    matches = re.findall(
                        r'https?://cdn\.higgsfield\.ai/[^\s"\'<>\\]+\.mp4[^\s"\'<>]*', body_norm)
                    for m in matches:
                        if m not in caught_cdn_urls:
                            caught_cdn_urls.append(m)
                            log(f"CDN URL in FNF response ({url}): {m}")
                except Exception as e:
                    log(f"handle_response error for {url}: {e}")
        page.on("response", handle_response)

        # Clear stale datadome cookie so DataDome SDK issues a fresh one during navigation.
        # A stale cookie (from a previous session) causes rt:'c' mismatch — clearing it
        # forces DataDome to run its full JS challenge and issue a new matching cookie.
        try:
            all_c = context.cookies()
            non_dd = [c for c in all_c if c["name"] != "datadome"]
            context.clear_cookies()
            if non_dd:
                context.add_cookies(non_dd)
            removed = len(all_c) - len(non_dd)
            log(f"Cleared {removed} datadome cookie(s) — fresh cookie will be issued on navigation")
        except Exception as e:
            log(f"Cookie clear warning: {e}")

        log("Loading homepage for DataDome + Clerk session init...")
        page.goto(HOME_URL, wait_until="domcontentloaded", timeout=90000)
        time.sleep(5)

        log("Navigating to AI Video (Seedance 2.0)...")
        page.goto(AI_VIDEO_URL, wait_until="domcontentloaded", timeout=90000)
        time.sleep(5)

        log("Filling prompt...")
        prompt_el = None
        for sel in ['div[contenteditable="true"]', 'textarea']:
            try:
                el = page.wait_for_selector(sel, timeout=8000)
                if el and el.is_visible():
                    prompt_el = el
                    break
            except Exception:
                continue

        if not prompt_el:
            context.close()
            print("FAILED: Could not find prompt input")
            sys.exit(1)

        # click(force=True) bypasses overlay pointer-event interception while keeping React events intact
        def force_click(el):
            el.click(force=True)

        # Clear old saved prompt and type the new one via real keyboard events.
        # innerHTML injection gets overwritten by React on next re-render (React
        # restores its internal state from the browser profile), so the old prompt
        # stays. keyboard.type() fires native keypress events React cannot ignore.
        force_click(prompt_el)
        time.sleep(0.3)
        page.keyboard.press("Control+a")
        page.keyboard.press("Delete")
        time.sleep(0.2)
        page.keyboard.type(prompt, delay=5)
        time.sleep(0.5)
        log(f"PROMPT ({len(prompt)} chars): {prompt}")
        log("Pausing 4s so you can verify the prompt in browser before Generate fires...")
        page.wait_for_timeout(4000)

        try:
            ar_map = {"9:16": ["9:16", "9/16", "portrait", "Portrait"], "16:9": ["16:9", "16/9", "landscape", "Landscape"], "1:1": ["1:1", "square", "Square"]}
            ar_texts = ar_map.get(aspect_ratio, [aspect_ratio])
            ar_found = False
            for ar_text in ar_texts:
                ar_btn = page.query_selector(f'button:has-text("{ar_text}")')
                if ar_btn and ar_btn.is_visible():
                    force_click(ar_btn)
                    log(f"Aspect ratio set: {ar_text}")
                    ar_found = True
                    time.sleep(0.5)
                    break
            if not ar_found:
                log(f"Aspect ratio button not found for {aspect_ratio}, using default")
        except Exception as e:
            log(f"Aspect ratio error: {e}")

        try:
            dur_found = False
            for dur_text in [f"{duration}s", f"{duration} s", str(duration)]:
                dur_btn = page.query_selector(f'button:has-text("{dur_text}")')
                if dur_btn and dur_btn.is_visible():
                    force_click(dur_btn)
                    log(f"Duration: {dur_text}")
                    dur_found = True
                    time.sleep(0.5)
                    break
            if not dur_found:
                all_btns = page.query_selector_all("button")
                btn_texts = [b.inner_text().strip() for b in all_btns if b.is_visible()]
                log(f"Duration button not found. Visible buttons: {btn_texts[:30]}")
        except Exception as e:
            log(f"Duration error: {e}")

        log("Clicking Generate...")
        gen_btn = None
        for sel in ['button:has-text("Generate")', 'button[type="submit"]']:
            try:
                btn = page.wait_for_selector(sel, timeout=5000)
                if btn and btn.is_enabled():
                    gen_btn = btn
                    break
            except Exception:
                continue

        if not gen_btn:
            context.close()
            print("FAILED: Could not find Generate button")
            sys.exit(1)

        # Token is captured from background FNF GET requests (user/settings/etc.)
        # that fire during page load — should already be available
        if not captured_token[0]:
            log("Waiting for token from background requests...")
            wait_t = time.time()
            while not captured_token[0] and time.time() - wait_t < 10:
                page.wait_for_timeout(500)
            if not captured_token[0]:
                log("Warning: token not yet captured, proceeding anyway")

        # Scroll to trigger lazy-loading of history thumbnail CDN URLs BEFORE
        # setting cdn_start_idx. History thumbnails in the right panel load
        # lazily — scrolling forces them to fire CDN requests now, so they land
        # at index < cdn_start_idx and are correctly excluded post-generate.
        log("Pre-scroll to flush history thumbnail CDN URLs before Generate...")
        try:
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(5000)
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(1000)
        except Exception:
            pass

        cdn_start_idx = len(caught_cdn_urls)  # mark pre-generate CDN URLs to filter them out
        force_click(gen_btn)
        log("Generate clicked. Waiting for route.fetch() job response...")

        # Wait for CDP to capture the real JSON job response.
        # DataDome flow: first POST → 200 "OK" (shadow) → 403 rt:c challenge →
        # SDK retries → second POST → 200 JSON with job ID.
        # captured_submitted[0] = True on first "OK"; keep waiting for real JSON.
        wait_start = time.time()
        while time.time() - wait_start < 180:
            if captured_job_resp[0] is not None or captured_error[0]:
                break
            # DataDome SDK doesn't auto-retry POSTs after challenge — do it ourselves
            if datadome_challenge_done[0] and not datadome_retried[0]:
                datadome_retried[0] = True
                log("DataDome challenge handled — waiting 3s then re-clicking Generate")
                page.wait_for_timeout(3000)
                try:
                    force_click(gen_btn)
                    log("Generate re-clicked after DataDome challenge")
                except Exception as e:
                    log(f"Re-click error: {e}")
            page.wait_for_timeout(1000)

        if captured_job_resp[0] is None and not captured_submitted[0]:
            err = captured_error[0] or "no response in 180s"
            context.close()
            print(f"FAILED: {err}")
            sys.exit(1)

        job_data = captured_job_resp[0] or {}
        if job_data:
            log(f"Job response: {json.dumps(job_data)[:300]}")
        else:
            log("No JSON job response captured — falling back to CDN URL watch")

        # Real JSON: {"id":"<project_id>","job_sets":[{"id":"<job_set_id>","type":"seedance_2_0",...}]}
        # Use job_sets[0].id as the poll target (maps to /jobs/v2/{job_set_id})
        job_id = None
        job_sets = job_data.get("job_sets", [])
        if job_sets and isinstance(job_sets, list):
            job_id = job_sets[0].get("id")
        if not job_id:
            job_id = job_data.get("id") or job_data.get("job_id") or job_data.get("jobId")
        if job_id:
            log(f"Job ID: {job_id}")
        else:
            log("No job ID in POST response — video will be watched via CDN URL capture")

        # Use browser fetch() for API calls — context.request uses a separate HTTP client
        # that gets blocked by Cloudflare (403). page.evaluate() uses Chrome's HTTP/2 stack
        # with the same cookies, TLS fingerprint, and headers as the page itself.
        # Must pass Authorization header explicitly — credentials:'include' triggers CORS preflight
        # which fails without the token. The page app always sends Bearer token on FNF requests.
        def browser_get(url):
            token = captured_token[0] or ""
            try:
                result = page.evaluate("""async ([url, token]) => {
                    try {
                        const headers = {'Origin': 'https://higgsfield.ai'};
                        if (token) headers['Authorization'] = 'Bearer ' + token;
                        const r = await fetch(url, {headers});
                        return {status: r.status, body: await r.text()};
                    } catch(e) {
                        return {status: 0, body: e.toString()};
                    }
                }""", [url, token])
                return result.get("status", 0), result.get("body", "")
            except Exception as e:
                return 0, str(e)

        working_url = None

        if job_id:
            # Probe candidates in priority order — page uses /jobs/{id}/status natively
            candidates = [
                f"{FNF_API_BASE}/jobs/{job_id}/status",
                f"{FNF_API_BASE}/job-sets/{job_id}",
                f"{FNF_API_BASE}/jobs/v2/{job_id}",
                f"{FNF_API_BASE}/jobs/{job_id}",
            ]
            for url in candidates:
                status_code, body_text = browser_get(url)
                log(f"Status probe {status_code}: {url} | {body_text[:150]}")
                if status_code == 200:
                    working_url = url
                    break

        video_url = None

        if working_url:
            log(f"Polling: {working_url}")
            poll_start = time.time()
            while time.time() - poll_start < MAX_WAIT_SECONDS:
                try:
                    status_code, body_text = browser_get(working_url)
                    if status_code == 200:
                        log(f"Poll response ({len(body_text)}B): {body_text}")
                        # Parse JSON and extract video URL from jobs[].results.raw.url
                        # Videos are served from CloudFront, not cdn.higgsfield.ai
                        try:
                            data = json.loads(body_text)
                            # Check jobs array for completed results
                            for job in (data.get("jobs") or []):
                                results = job.get("results") or {}
                                for quality in ["raw", "min"]:
                                    r = results.get(quality) or {}
                                    u = r.get("url") or ""
                                    if u and ".mp4" in u:
                                        if quality == "raw" or not video_url:
                                            video_url = u
                                if video_url:
                                    break
                            if video_url:
                                log(f"Video URL from job results: {video_url}")
                                break
                            # Fallback: recursive search for any .mp4 URL
                            def find_mp4_urls(obj, depth=0):
                                if depth > 20:
                                    return []
                                found = []
                                if isinstance(obj, str):
                                    normalized = obj.replace('\\/', '/')
                                    if normalized.startswith("http") and ".mp4" in normalized:
                                        found.append(normalized.split('"')[0].split("'")[0])
                                    else:
                                        ms = re.findall(r'https?://[^\s"\'<>\\]+\.mp4[^\s"\'<>]*', normalized)
                                        found.extend(ms)
                                elif isinstance(obj, dict):
                                    for v in obj.values():
                                        found.extend(find_mp4_urls(v, depth + 1))
                                elif isinstance(obj, list):
                                    for item in obj:
                                        found.extend(find_mp4_urls(item, depth + 1))
                                return found
                            all_mp4s = find_mp4_urls(data)
                            if all_mp4s:
                                video_url = next((u for u in all_mp4s if "_min" not in u and "thumbnail" not in u), all_mp4s[0])
                                log(f"Video URL from recursive search: {video_url}")
                                break
                            top_status = (data.get("status") or data.get("state") or "").lower()
                            if top_status in ["failed", "error", "cancelled"]:
                                context.close()
                                print(f"FAILED: Job failed: {top_status}")
                                sys.exit(1)
                            log(f"Poll status: {top_status or 'in_progress'} — still waiting")
                        except Exception as pe:
                            log(f"Poll parse error: {pe}")
                except Exception as e:
                    log(f"Poll error: {e}")
                # Scroll to trigger lazy-loaded video elements
                try:
                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    page.wait_for_timeout(500)
                    page.evaluate("window.scrollTo(0, 0)")
                except Exception:
                    pass
                page.wait_for_timeout(9500)
                log(f"Polling... {int(time.time() - poll_start)}s")
        else:
            log("No working status endpoint — watching page for new CDN URLs post-generate")
            cdn_wait_start = time.time()
            token = captured_token[0]
            # If we have a job_id, poll its status directly via browser fetch()
            job_status_url = f"{FNF_API_BASE}/jobs/{job_id}/status" if job_id else None
            fnf_poll_endpoints = [
                f"{FNF_API_BASE}/jobs/v2?limit=10",
                f"{FNF_API_BASE}/jobs?limit=10",
            ]
            while time.time() - cdn_wait_start < MAX_WAIT_SECONDS:
                elapsed_cdn = int(time.time() - cdn_wait_start)
                new_cdns = caught_cdn_urls[cdn_start_idx:]
                # Only use CDN URLs after CDN_MIN_WAIT seconds — history thumbnails
                # fire CDN requests within 5-10s of Generate; real videos take 2-5min.
                # This prevents grabbing a history thumbnail as the generated video.
                if new_cdns and elapsed_cdn >= CDN_MIN_WAIT:
                    video_url = next((u for u in new_cdns if "_min" not in u), new_cdns[-1])
                    break

                # Scroll to trigger lazy-loaded video elements
                try:
                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    page.wait_for_timeout(500)
                    page.evaluate("window.scrollTo(0, 0)")
                except Exception:
                    pass

                # Scan page DOM for newly appeared CDN URLs
                try:
                    content = page.content()
                    matches = re.findall(r'https://cdn\.higgsfield\.ai/[^\s"\'<>]+\.mp4', content)
                    new_matches = [m for m in matches if m not in caught_cdn_urls[:cdn_start_idx]]
                    if new_matches:
                        video_url = next((m for m in new_matches if "_min" not in m), new_matches[-1])
                        break
                except Exception:
                    pass

                # Poll job status directly via browser fetch() every 15s
                elapsed = int(time.time() - cdn_wait_start)
                if elapsed > 0 and elapsed % 15 < 10:
                    # Primary: specific job status endpoint
                    if job_status_url:
                        sc, body = browser_get(job_status_url)
                        log(f"Job status poll {sc}: {body[:200]}")
                        if sc == 200:
                            matches = re.findall(r'https://cdn\.higgsfield\.ai/[^\s"\'<>]+\.mp4', body)
                            if matches:
                                video_url = next((m for m in matches if "_min" not in m), matches[-1])
                                log(f"CDN URL from job status: {video_url}")
                                break
                            try:
                                data = json.loads(body)
                                status = (data.get("status") or data.get("state") or "").lower()
                                if status in ["failed", "error", "cancelled"]:
                                    context.close()
                                    print(f"FAILED: Job failed: {status}")
                                    sys.exit(1)
                            except Exception:
                                pass
                    # Fallback: generic job list endpoints
                    for ep in fnf_poll_endpoints:
                        sc, body = browser_get(ep)
                        if sc == 200:
                            matches = re.findall(r'https://cdn\.higgsfield\.ai/[^\s"\'<>]+\.mp4', body)
                            if matches:
                                log(f"CDN URL from FNF poll {ep}")
                                video_url = next((m for m in matches if "_min" not in m), matches[-1])
                                break
                    if video_url:
                        break

                # After job completes, poll aggressively
                wait_ms = 2000 if job_completed_flag[0] else 10000
                page.wait_for_timeout(wait_ms)
                log(f"Waiting for CDN URL... {int(time.time() - cdn_wait_start)}s")

        context.close()

    if not video_url:
        print(f"FAILED: Timed out after {MAX_WAIT_SECONDS}s")
        sys.exit(1)

    log(f"Downloading from: {video_url}")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    ok, result = download_video(video_url, output_path)
    if not ok:
        print(f"FAILED: {result}")
        sys.exit(1)

    print(output_path)
    log(f"Video saved: {output_path} ({result} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--duration", type=int, default=4)
    parser.add_argument("--aspect_ratio", default="9:16")
    args = parser.parse_args()

    run(args.prompt, args.output, args.duration, args.aspect_ratio)
