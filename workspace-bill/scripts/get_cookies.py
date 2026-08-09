#!/usr/bin/env python3
"""
One-time session setup for Higgsfield AI.
Opens a visible browser — log in manually (including OTP) — session saved permanently.
Usage: python3 get_cookies.py
"""

import time
import sys
import os
from playwright.sync_api import sync_playwright

PROFILE_DIR = "/home/badman/.openclaw/browser-profile"
HOME_URL = "https://higgsfield.ai"


def main():
    os.makedirs(PROFILE_DIR, exist_ok=True)
    print(f"Opening browser with persistent profile at: {PROFILE_DIR}")
    print("Log in to Higgsfield (including OTP). Window will close automatically when done.")
    print("Waiting up to 3 minutes...")

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=False,
            args=["--no-sandbox", "--disable-dev-shm-usage"],
            viewport={"width": 1280, "height": 900},
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        page.goto(HOME_URL, wait_until="domcontentloaded", timeout=30000)

        print("\n>>> Log in to Higgsfield in the browser that opened.")
        print(">>> After logging in, the script will detect it and close automatically.")
        print(">>> Waiting up to 5 minutes...\n")

        deadline = time.time() + 300
        logged_in = False

        while time.time() < deadline:
            try:
                # Navigate to AI video page — only renders the full UI when logged in
                current_url = page.url
                if "higgsfield.ai" in current_url:
                    # Check for "Sign up for free" modal = logged out
                    signup_modal = page.query_selector('button:has-text("Sign up for free")')
                    # Check for the generate UI = logged in
                    gen_btn = page.query_selector('button:has-text("Generate")')
                    if gen_btn and not signup_modal:
                        logged_in = True
                        print("Logged in detected — saving session and closing.")
                        break
                    if not logged_in and "ai/video" not in current_url:
                        # Navigate to AI video page so we can detect login state properly
                        try:
                            page.goto("https://higgsfield.ai/ai/video?model=seedance_2_0",
                                      wait_until="domcontentloaded", timeout=15000)
                            time.sleep(3)
                        except Exception:
                            pass
            except Exception:
                pass
            time.sleep(3)

        context.close()

    if not logged_in:
        print("FAILED: Timed out — session not saved. Run again and log in within 5 minutes.")
        sys.exit(1)

    print(f"\nSession saved to: {PROFILE_DIR}")
    print("Done. Bill will reuse this session.")
    print("Re-run this script only if you get logged-out errors.")


if __name__ == "__main__":
    main()
