#!/usr/bin/env python3
"""
Nano Banana Pro — browser automation for Higgsfield image generation.
Usage: python3 nano_banana_pro.py --prompt "..." --output "/path/to/output.jpg" [--aspect_ratio 4:5]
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
AI_IMAGE_URL = "https://higgsfield.ai/ai/image?model=nano-banana-pro"
PROFILE_DIR = "/home/badman/.openclaw/browser-profile"
FNF_API_BASE = "https://fnf.higgsfield.ai"
CDN_HOST = "cdn.higgsfield.ai"
MAX_WAIT_SECONDS = 300

CHROME_VERSION = "145.0.7632.6"
CHROME_MAJOR = "145"

# Non-capturing groups so re.findall returns strings, not tuples
IMG_CDN_REGEX = r'https://(?:cdn\.higgsfield\.ai|[a-z0-9]+\.cloudfront\.net)/[^\s"\'<>\\]+\.(?:jpg|jpeg|png|webp)(?:\?[^\s"\'<>]*)?'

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


def download_image(url, output_path):
    for attempt in range(3):
        r = requests.get(url, stream=True, timeout=60)
        if r.status_code == 404:
            if attempt < 2:
                log(f"Download 404 — retrying in 5s (attempt {attempt+1}/3)")
                time.sleep(5)
                continue
            return False, f"Image URL returned 404 after 3 attempts — CDN not ready"
        r.raise_for_status()
        with open(output_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
        size = os.path.getsize(output_path)
        if size < 10240:
            os.remove(output_path)
            return False, f"File too small ({size} bytes)"
        return True, size
    return False, "Download failed after 3 attempts"


def find_image_url(obj, depth=0):
    """Recursively search for a CDN image URL in parsed JSON."""
    if depth > 20:
        return None
    if isinstance(obj, str):
        normalized = obj.replace('\\/', '/')
        ms = re.findall(IMG_CDN_REGEX, normalized)
        if ms:
            return ms[0]
        if normalized.startswith("http") and any(
            ext in normalized.lower() for ext in ['.jpg', '.jpeg', '.png', '.webp']
        ):
            return normalized.split('"')[0].split("'")[0]
    elif isinstance(obj, dict):
        # Check jobs[].results.raw/min.url first
        for job in (obj.get("jobs") or []):
            results = job.get("results") or {}
            for quality in ["raw", "min"]:
                r = results.get(quality) or {}
                u = r.get("url") or ""
                if u and any(ext in u.lower() for ext in ['.jpg', '.jpeg', '.png', '.webp']):
                    return u
        for v in obj.values():
            found = find_image_url(v, depth + 1)
            if found:
                return found
    elif isinstance(obj, list):
        for item in obj:
            found = find_image_url(item, depth + 1)
            if found:
                return found
    return None


def run(prompt, output_path, aspect_ratio):
    if not os.path.exists(PROFILE_DIR):
        print(f"FAILED: Browser profile not found at {PROFILE_DIR} — run get_cookies.py first")
        sys.exit(1)

    for lock_file in ["SingletonLock", "SingletonSocket", "SingletonCookie"]:
        lock_path = os.path.join(PROFILE_DIR, lock_file)
        try:
            os.remove(lock_path)
            log(f"Removed stale lock: {lock_path}")
        except FileNotFoundError:
            pass

    if not os.environ.get("DISPLAY"):
        os.environ["DISPLAY"] = ":1"
        log("Set DISPLAY=:1")
    if "XAUTHORITY" not in os.environ:
        gdm_xauth = "/run/user/1000/gdm/Xauthority"
        if os.path.exists(gdm_xauth):
            os.environ["XAUTHORITY"] = gdm_xauth
            log(f"Set XAUTHORITY={gdm_xauth}")

    captured_token = [None]
    captured_job_resp = [None]
    captured_submitted = [False]
    captured_error = [None]
    job_completed_flag = [False]
    datadome_challenge_done = [False]
    datadome_retried = [False]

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

        context.set_extra_http_headers({
            "sec-ch-ua": f'"Google Chrome";v="{CHROME_MAJOR}", "Chromium";v="{CHROME_MAJOR}", "Not/A)Brand";v="8"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Linux"',
            "accept-language": "en-US,en;q=0.9",
        })

        def handle_request(request):
            if "fnf.higgsfield.ai" in request.url:
                log(f"FNF request: {request.method} {request.url}")
                auth = request.headers.get("authorization", "")
                if auth.startswith("Bearer "):
                    captured_token[0] = auth[7:]

        page.on("request", handle_request)

        # CDP response-stage interception — capture job POST response and handle DataDome
        cdp = context.new_cdp_session(page)
        try:
            cdp.send("Fetch.enable", {
                "patterns": [
                    {"urlPattern": "*fnf.higgsfield.ai*", "requestStage": "Response"},
                ]
            })
            log("CDP: response-stage interception enabled")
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
            method = event.get("request", {}).get("method", "")
            log(f"CDP ← {status} {method} {req_url}")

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

            if status in [200, 201, 202] and method == "POST":
                # Skip non-job endpoints
                skip_endpoints = ["/workspaces/context", "/workspaces/settings", "/tours", "/surveys"]
                if any(skip in req_url for skip in skip_endpoints):
                    _continue()
                    return
                try:
                    parsed = json.loads(body_str)
                    if parsed.get("message") == "Workspace context set successfully":
                        _continue()
                        return
                    captured_job_resp[0] = parsed
                    log("CDP: job POST response captured (JSON)")
                except Exception:
                    log("CDP: non-JSON POST 200 — waiting for real JSON")
                    captured_submitted[0] = True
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

        caught_cdn_urls = []

        def handle_ws(ws):
            log(f"WebSocket: {ws.url}")
            def on_frame(payload):
                payload_str = payload.get("payload", "") if isinstance(payload, dict) else str(payload)
                if CDN_HOST in payload_str or "cloudfront" in payload_str:
                    log(f"WS frame with CDN: {payload_str[:300]}")
                    matches = re.findall(IMG_CDN_REGEX, payload_str)
                    for m in matches:
                        if m not in caught_cdn_urls:
                            caught_cdn_urls.append(m)
                            log(f"CDN URL from WebSocket: {m}")
            ws.on("framereceived", on_frame)
        page.on("websocket", handle_ws)

        def handle_response(response):
            url = response.url
            if (any(ext in url.lower() for ext in ['.jpg', '.jpeg', '.png', '.webp'])
                    and response.status in [200, 206]
                    and (CDN_HOST in url or "cloudfront.net" in url)):
                if url not in caught_cdn_urls:
                    caught_cdn_urls.append(url)
                    log(f"CDN image from response: {url}")
            elif "fnf.higgsfield.ai" in url and response.status == 200:
                try:
                    body_bytes = response.body()
                    body_text = body_bytes.decode("utf-8", errors="replace")
                    if "/jobs/" in url and "/status" in url:
                        log(f"Job status: {body_text[:200]}")
                        try:
                            sd = json.loads(body_text)
                            if sd.get("status") in ["completed", "done", "success", "finished", "succeeded"]:
                                job_completed_flag[0] = True
                                log("Job completed flag set")
                        except Exception:
                            pass
                    body_norm = body_text.replace('\\/', '/')
                    matches = re.findall(IMG_CDN_REGEX, body_norm)
                    for m in matches:
                        if m not in caught_cdn_urls:
                            caught_cdn_urls.append(m)
                            log(f"CDN URL in FNF response: {m}")
                except Exception as e:
                    log(f"handle_response error for {url}: {e}")
        page.on("response", handle_response)

        # browser_get: use Chrome's own HTTP stack to avoid Cloudflare blocks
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

        # Clear stale datadome cookie
        try:
            all_c = context.cookies()
            non_dd = [c for c in all_c if c["name"] != "datadome"]
            context.clear_cookies()
            if non_dd:
                context.add_cookies(non_dd)
            log(f"Cleared {len(all_c) - len(non_dd)} datadome cookie(s)")
        except Exception as e:
            log(f"Cookie clear warning: {e}")

        log("Loading homepage for DataDome + Clerk session init...")
        page.goto(HOME_URL, wait_until="domcontentloaded", timeout=90000)
        time.sleep(5)

        log("Navigating to AI Image (Nano Banana Pro)...")
        page.goto(AI_IMAGE_URL, wait_until="domcontentloaded", timeout=90000)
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

        def force_click(el):
            el.click(force=True)

        # keyboard.type() fires native keypress events React cannot ignore —
        # innerHTML injection gets overwritten by React restoring its internal state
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

        # Set aspect ratio
        try:
            ar_map = {
                "4:5":  ["4:5", "4/5"],
                "1:1":  ["1:1", "square", "Square"],
                "9:16": ["9:16", "9/16", "portrait", "Portrait"],
                "16:9": ["16:9", "16/9", "landscape", "Landscape"],
            }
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

        if not captured_token[0]:
            log("Waiting for token from background requests...")
            wait_t = time.time()
            while not captured_token[0] and time.time() - wait_t < 10:
                page.wait_for_timeout(500)

        # Pre-scroll to flush history CDN URLs before setting cdn_start_idx
        log("Pre-scroll to flush history CDN URLs before Generate...")
        try:
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(3000)
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(1000)
        except Exception:
            pass

        # Snapshot existing job IDs so we can detect the NEW job after Generate
        pre_generate_job_ids = set()
        try:
            sc, body = browser_get(f"{FNF_API_BASE}/jobs?limit=20")
            if sc == 200:
                data = json.loads(body)
                for job in data.get("jobs", []):
                    pre_generate_job_ids.add(job.get("job_set_id", ""))
                log(f"Pre-generate snapshot: {len(pre_generate_job_ids)} existing jobs")
        except Exception as e:
            log(f"Pre-generate snapshot error: {e}")

        cdn_start_idx = len(caught_cdn_urls)
        force_click(gen_btn)
        log("Generate clicked. Waiting for job response...")

        # Wait for CDP to capture the JSON job response (max 60s)
        wait_start = time.time()
        while time.time() - wait_start < 60:
            if captured_job_resp[0] is not None or captured_error[0]:
                break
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

        if captured_error[0]:
            context.close()
            print(f"FAILED: {captured_error[0]}")
            sys.exit(1)
        if captured_job_resp[0] is None and not captured_submitted[0]:
            log("No job POST captured in 60s — falling through to Priority 4 job detection")

        job_data = captured_job_resp[0] or {}
        if job_data:
            log(f"Job response: {json.dumps(job_data)[:300]}")

        # Priority 1: image URL directly in the POST response (synchronous generation)
        image_url = find_image_url(job_data) if job_data else None
        if image_url:
            log(f"Image URL directly in POST response: {image_url}")

        # Priority 2: CDN URL already captured from network responses
        if not image_url:
            new_cdns = caught_cdn_urls[cdn_start_idx:]
            if new_cdns:
                image_url = new_cdns[-1]
                log(f"Image URL from CDN capture: {image_url}")

        # Priority 3: poll job status endpoint
        if not image_url:
            job_id = None
            job_sets = job_data.get("job_sets", [])
            if job_sets and isinstance(job_sets, list):
                job_id = job_sets[0].get("id")
            if not job_id:
                job_id = (job_data.get("id") or job_data.get("job_id") or job_data.get("jobId"))
            if job_id:
                log(f"Job ID: {job_id}")

            working_url = None
            if job_id:
                candidates = [
                    f"{FNF_API_BASE}/jobs/{job_id}/status",
                    f"{FNF_API_BASE}/job-sets/{job_id}",
                    f"{FNF_API_BASE}/jobs/v2/{job_id}",
                    f"{FNF_API_BASE}/jobs/{job_id}",
                ]
                for cand_url in candidates:
                    sc, body = browser_get(cand_url)
                    log(f"Status probe {sc}: {cand_url} | {body[:100]}")
                    if sc == 200:
                        working_url = cand_url
                        break

            if working_url:
                log(f"Polling: {working_url}")
                poll_start = time.time()
                while time.time() - poll_start < MAX_WAIT_SECONDS:
                    sc, body_text = browser_get(working_url)
                    if sc == 200:
                        log(f"Poll ({len(body_text)}B): {body_text[:200]}")
                        try:
                            data = json.loads(body_text)
                            found = find_image_url(data)
                            if found:
                                image_url = found
                                log(f"Image URL from poll: {image_url}")
                                break
                            top_status = (data.get("status") or data.get("state") or "").lower()
                            if top_status in ["failed", "error", "cancelled"]:
                                context.close()
                                print(f"FAILED: Job {top_status}")
                                sys.exit(1)
                            log(f"Status: {top_status or 'pending'}")
                        except Exception as pe:
                            log(f"Poll parse: {pe}")

                    # Also check CDN captures between polls
                    new_cdns = caught_cdn_urls[cdn_start_idx:]
                    if new_cdns:
                        image_url = new_cdns[-1]
                        log(f"Image URL from CDN (mid-poll): {image_url}")
                        break

                    wait_ms = 2000 if job_completed_flag[0] else 5000
                    page.wait_for_timeout(wait_ms)
                    log(f"Polling... {int(time.time() - poll_start)}s")

        # Priority 4: CDN stream + new job detection fallback
        if not image_url:
            log("No URL yet — watching CDN stream and new jobs...")
            cdn_wait_start = time.time()
            while time.time() - cdn_wait_start < MAX_WAIT_SECONDS:
                # Check CDN captures since Generate
                new_cdns = caught_cdn_urls[cdn_start_idx:]
                if new_cdns:
                    image_url = new_cdns[-1]
                    log(f"Image URL from CDN stream: {image_url}")
                    break

                # DOM scan
                try:
                    content = page.content()
                    matches = re.findall(IMG_CDN_REGEX, content)
                    prev = caught_cdn_urls[:cdn_start_idx]
                    new_matches = [m for m in matches if m not in prev]
                    if new_matches:
                        image_url = new_matches[-1]
                        log(f"Image URL from DOM: {image_url}")
                        break
                except Exception:
                    pass

                # Poll jobs list — find NEW nano_banana job not in pre-generate snapshot
                sc, body = browser_get(f"{FNF_API_BASE}/jobs?limit=20")
                if sc == 200:
                    try:
                        data = json.loads(body)
                        for job in data.get("jobs", []):
                            jtype = job.get("job_set_type", "")
                            jid = job.get("job_set_id", "")
                            if "nano_banana" not in jtype:
                                continue
                            if jid in pre_generate_job_ids:
                                continue
                            log(f"New nano_banana job detected: {jid} ({jtype})")
                            results = job.get("results") or {}
                            for quality in ["raw", "min"]:
                                r = results.get(quality) or {}
                                u = r.get("url", "")
                                if u and any(ext in u.lower() for ext in ['.jpg', '.jpeg', '.png', '.webp']):
                                    image_url = u
                                    log(f"Image URL from new job: {image_url}")
                                    break
                            if image_url:
                                break
                    except Exception as e:
                        log(f"Jobs list parse error: {e}")

                if image_url:
                    break

                wait_ms = 2000 if job_completed_flag[0] else 5000
                page.wait_for_timeout(wait_ms)
                log(f"Waiting... {int(time.time() - cdn_wait_start)}s")

        context.close()

    if not image_url:
        print(f"FAILED: Timed out after {MAX_WAIT_SECONDS}s — no image URL captured")
        sys.exit(1)

    # Strip _thumbnail suffix to get full resolution image
    image_url = re.sub(r'_thumbnail(\.(jpg|jpeg|png|webp))', r'\1', image_url)
    log(f"Downloading from: {image_url}")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    ok, result = download_image(image_url, output_path)
    if not ok:
        print(f"FAILED: {result}")
        sys.exit(1)

    print(output_path)
    log(f"Image saved: {output_path} ({result} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--aspect_ratio", default="4:5")
    args = parser.parse_args()

    run(args.prompt, args.output, args.aspect_ratio)
