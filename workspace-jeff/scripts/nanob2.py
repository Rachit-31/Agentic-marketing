#!/usr/bin/env python3
"""
Nano Banana 2 browser automation for Jeff (Image Agent)
Usage: python3 nanob2.py --prompt "..." --output "/path/to/output.jpg" [--aspect_ratio 4:5]
Prints: output file path on success, or "FAILED: reason" on error
"""

import argparse
import sys
import time
import os
import requests
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

HOME_URL = "https://higgsfield.ai"
NANOB2_URL = "https://higgsfield.ai/nano-banana-2"
PROFILE_DIR = "/home/badman/.openclaw/browser-profile"

MAX_WAIT_SECONDS = 300  # 5 minutes


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def is_logged_in(page):
    try:
        time.sleep(3)
        return page.query_selector("text=Login") is None
    except Exception:
        return False


def download_image(url, output_path):
    r = requests.get(url, stream=True, timeout=60)
    r.raise_for_status()
    with open(output_path, "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)
    size = os.path.getsize(output_path)
    if size < 10240:
        os.remove(output_path)
        return False, f"File too small ({size} bytes)"
    return True, size


def run(prompt, output_path, aspect_ratio):
    if not os.path.exists(PROFILE_DIR):
        print(f"FAILED: Browser profile not found at {PROFILE_DIR} — run get_cookies.py first")
        sys.exit(1)

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=True,
            args=["--no-sandbox", "--disable-dev-shm-usage"],
            viewport={"width": 1280, "height": 900},
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        log("Navigating to Higgsfield to verify session...")
        page.goto(HOME_URL, wait_until="domcontentloaded", timeout=30000)
        if not is_logged_in(page):
            context.close()
            print("FAILED: Not logged in — run get_cookies.py to set up your session")
            sys.exit(1)
        log("Session valid. Proceeding.")

        log(f"Navigating to Nano Banana 2: {NANOB2_URL}")
        page.goto(NANOB2_URL, wait_until="domcontentloaded", timeout=30000)
        time.sleep(4)
        log(f"Page URL: {page.url}")

        if "404" in page.inner_text("body")[:100]:
            context.close()
            print("FAILED: Nano Banana 2 page returned 404")
            sys.exit(1)

        log("Filling prompt...")
        prompt_selectors = [
            'textarea[placeholder*="prompt" i]',
            'textarea[placeholder*="describe" i]',
            'textarea[placeholder*="enter" i]',
            'textarea',
            'div[contenteditable="true"]',
        ]
        prompt_filled = False
        for sel in prompt_selectors:
            try:
                el = page.wait_for_selector(sel, timeout=5000)
                if el and el.is_visible():
                    el.click()
                    el.fill(prompt)
                    log(f"Prompt filled using: {sel}")
                    prompt_filled = True
                    break
            except Exception:
                continue

        if not prompt_filled:
            context.close()
            print("FAILED: Could not find prompt input on Nano Banana 2 page")
            sys.exit(1)

        time.sleep(1)

        try:
            ar_sel = page.query_selector(f'button:has-text("{aspect_ratio}"), [data-value="{aspect_ratio}"], [aria-label*="{aspect_ratio}"]')
            if ar_sel:
                ar_sel.click()
                log(f"Aspect ratio set to {aspect_ratio}")
        except Exception:
            log("Aspect ratio selector not found, using default")

        log("Submitting generation...")
        submit_selectors = [
            'button:has-text("Generate")',
            'button[type="submit"]',
            'button:has-text("Create")',
            'button:has-text("Run")',
        ]
        submitted = False
        for sel in submit_selectors:
            try:
                btn = page.wait_for_selector(sel, timeout=5000)
                if btn and btn.is_enabled():
                    btn.click()
                    log(f"Submitted using: {sel}")
                    submitted = True
                    break
            except Exception:
                continue

        if not submitted:
            context.close()
            print("FAILED: Could not find generate button")
            sys.exit(1)

        log("Generation submitted. Waiting for image...")
        time.sleep(5)

        caught_image_urls = []

        def handle_response(response):
            url = response.url
            if any(ext in url.lower() for ext in [".jpg", ".jpeg", ".png", ".webp"]) and response.status == 200:
                if any(w in url for w in ["generated", "output", "result", "image", "cdn"]):
                    caught_image_urls.append(url)
                    log(f"Caught image URL: {url}")

        page.on("response", handle_response)

        image_url = None
        start_time = time.time()

        while time.time() - start_time < MAX_WAIT_SECONDS:
            elapsed = int(time.time() - start_time)
            log(f"Waiting... {elapsed}s elapsed")

            if caught_image_urls:
                image_url = caught_image_urls[-1]
                break

            try:
                imgs = page.query_selector_all('img[src*="generated"], img[src*="output"], img[src*="result"], img[src*="cdn"]')
                for img in imgs:
                    src = img.get_attribute("src")
                    if src and src.startswith("http"):
                        image_url = src
                        log(f"Image URL from img element: {image_url}")
                        break
                if image_url:
                    break
            except Exception:
                pass

            try:
                dl = page.query_selector('a[download], a[href*=".jpg"], a[href*=".png"], a[href*="download"]')
                if dl:
                    href = dl.get_attribute("href")
                    if href and href.startswith("http"):
                        image_url = href
                        break
            except Exception:
                pass

            try:
                err_el = page.query_selector('[class*="error" i], [class*="failed" i]')
                if err_el and err_el.is_visible():
                    err_text = err_el.inner_text()
                    context.close()
                    print(f"FAILED: Generation error: {err_text[:200]}")
                    sys.exit(1)
            except Exception:
                pass

            time.sleep(8)

        context.close()

        if not image_url:
            print(f"FAILED: Timed out waiting for image after {MAX_WAIT_SECONDS}s")
            sys.exit(1)

        log(f"Downloading image from: {image_url}")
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
