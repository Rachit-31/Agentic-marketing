#!/usr/bin/env python3
"""Quick probe: fetch full job-set body for a completed job to understand structure."""
import sys, time, json, os
from playwright.sync_api import sync_playwright

PROFILE_DIR = "/home/badman/.openclaw/browser-profile"
JOB_SET_ID = "1c1cc0b7-a6f9-4dd8-b587-28210bc7b6e1"
FNF_API_BASE = "https://fnf.higgsfield.ai"
CHROME_VERSION = "145.0.7632.6"
CHROME_MAJOR = "145"

def run():
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=False,
            args=["--no-sandbox", "--disable-dev-shm-usage",
                  "--disable-blink-features=AutomationControlled", "--window-size=1280,900"],
            viewport={"width": 1280, "height": 900},
            user_agent=f"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{CHROME_VERSION} Safari/537.36",
        )
        page = context.new_page()
        captured_token = [None]
        def handle_request(req):
            if "fnf.higgsfield.ai" in req.url:
                auth = req.headers.get("authorization", "")
                if auth.startswith("Bearer "):
                    captured_token[0] = auth[7:]
        page.on("request", handle_request)

        page.goto("https://higgsfield.ai/ai/video?model=seedance_2_0", wait_until="domcontentloaded", timeout=30000)
        time.sleep(10)  # let token be captured from FNF API requests

        token = captured_token[0] or ""
        print(f"Token captured: {bool(token)}", flush=True)

        url = f"{FNF_API_BASE}/job-sets/{JOB_SET_ID}"
        result = page.evaluate("""async ([url, token]) => {
            const headers = {'Origin': 'https://higgsfield.ai'};
            if (token) headers['Authorization'] = 'Bearer ' + token;
            const r = await fetch(url, {headers});
            return {status: r.status, body: await r.text()};
        }""", [url, token])

        status = result.get("status")
        body = result.get("body", "")
        print(f"Status: {status}", flush=True)
        print(f"Body ({len(body)}B):", flush=True)
        print(body, flush=True)

        try:
            data = json.loads(body)
            print("\n--- JSON keys ---", flush=True)
            def print_keys(obj, prefix=""):
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        full_key = f"{prefix}.{k}" if prefix else k
                        if isinstance(v, str) and len(v) > 0:
                            print(f"  {full_key} = {v[:200]}", flush=True)
                        elif isinstance(v, (dict, list)):
                            print_keys(v, full_key)
                elif isinstance(obj, list):
                    for i, item in enumerate(obj):
                        print_keys(item, f"{prefix}[{i}]")
            print_keys(data)
        except Exception as e:
            print(f"JSON parse error: {e}", flush=True)

        context.close()

if __name__ == "__main__":
    run()
