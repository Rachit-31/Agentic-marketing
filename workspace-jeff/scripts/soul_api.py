#!/usr/bin/env python3
"""
Higgsfield Soul API — image generation via cloud.higgsfield.ai
Usage: python3 soul_api.py --prompt "..." --output "/path/to/output.jpg" [--aspect_ratio 4:5]
Prints: output file path on success, or "FAILED: reason" on error
"""

import argparse
import sys
import time
import os
import re
import json
import requests

BASE_URL = "https://cloud.higgsfield.ai"
KEY_ID = "7bebac6d-b144-4033-9c99-4718725975dd"
KEY_SECRET = ""
AUTH_HEADER = f"Key {KEY_ID}:{KEY_SECRET}"

MAX_WAIT_SECONDS = 300  # 5 minutes
POLL_INTERVAL = 10      # seconds between status checks


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def find_image_url(obj, depth=0):
    """Recursively search any nested structure for an image URL."""
    if depth > 15:
        return None
    if isinstance(obj, str):
        obj = obj.replace("\\/", "/")
        if obj.startswith("http") and any(ext in obj.lower() for ext in [".jpg", ".jpeg", ".png", ".webp"]):
            return obj
        matches = re.findall(r'https?://[^\s"\'<>\\]+(?:\.jpg|\.jpeg|\.png|\.webp)[^\s"\'<>]*', obj)
        if matches:
            return matches[0]
    elif isinstance(obj, dict):
        for v in obj.values():
            r = find_image_url(v, depth + 1)
            if r:
                return r
    elif isinstance(obj, list):
        for item in obj:
            r = find_image_url(item, depth + 1)
            if r:
                return r
    return None


def generate(prompt, aspect_ratio):
    headers = {
        "Authorization": AUTH_HEADER,
        "Content-Type": "application/json",
    }
    payload = {
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
    }
    log(f"POST {BASE_URL}/v1/text2image/soul")
    log(f"Payload: {json.dumps(payload)}")

    try:
        resp = requests.post(
            f"{BASE_URL}/v1/text2image/soul",
            json=payload,
            headers=headers,
            timeout=30,
        )
    except Exception as e:
        return None, f"Request error: {e}"

    log(f"Response {resp.status_code}: {resp.text[:400]}")

    if resp.status_code not in [200, 201, 202]:
        return None, f"HTTP {resp.status_code}: {resp.text[:300]}"

    try:
        data = resp.json()
    except Exception:
        return None, f"Non-JSON response: {resp.text[:200]}"

    request_id = (
        data.get("request_id")
        or data.get("requestId")
        or data.get("id")
        or data.get("job_id")
    )
    if not request_id:
        return None, f"No request_id in response: {resp.text[:300]}"

    log(f"Request ID: {request_id}")
    return request_id, None


def poll(request_id):
    url = f"{BASE_URL}/requests/{request_id}/status"
    headers = {"Authorization": AUTH_HEADER}

    poll_start = time.time()
    poll_num = 0
    while time.time() - poll_start < MAX_WAIT_SECONDS:
        poll_num += 1
        try:
            resp = requests.get(url, headers=headers, timeout=30)
        except Exception as e:
            log(f"Poll {poll_num} error: {e}")
            time.sleep(POLL_INTERVAL)
            continue

        log(f"Poll {poll_num} ({resp.status_code}): {resp.text[:400]}")

        if resp.status_code != 200:
            time.sleep(POLL_INTERVAL)
            continue

        try:
            data = resp.json()
        except Exception:
            time.sleep(POLL_INTERVAL)
            continue

        status = (
            data.get("status")
            or data.get("state")
            or ""
        ).lower()

        if status == "completed":
            image_url = find_image_url(data)
            if image_url:
                log(f"Image URL: {image_url}")
                return image_url, None
            return None, f"Completed but no image URL found: {resp.text[:400]}"

        if status in ["failed", "error", "nsfw", "cancelled"]:
            return None, f"Generation {status}: {resp.text[:300]}"

        elapsed = int(time.time() - poll_start)
        log(f"Status: {status or 'unknown'} — {elapsed}s elapsed")
        time.sleep(POLL_INTERVAL)

    return None, f"Timed out after {MAX_WAIT_SECONDS}s"


def download(url, output_path):
    log(f"Downloading: {url}")
    try:
        resp = requests.get(url, stream=True, timeout=60)
        resp.raise_for_status()
    except Exception as e:
        return False, f"Download error: {e}"

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "wb") as f:
        for chunk in resp.iter_content(chunk_size=8192):
            f.write(chunk)

    size = os.path.getsize(output_path)
    if size < 10240:
        os.remove(output_path)
        return False, f"File too small ({size} bytes) — not a real image"

    file_check = os.popen(f'file "{output_path}"').read()
    if any(x in file_check.lower() for x in ["json", "ascii", "text"]):
        os.remove(output_path)
        return False, "Downloaded file is not an image — contains text/JSON"

    return True, size


def run(prompt, output_path, aspect_ratio):
    request_id, err = generate(prompt, aspect_ratio)
    if err:
        print(f"FAILED: {err}")
        sys.exit(1)

    image_url, err = poll(request_id)
    if err:
        print(f"FAILED: {err}")
        sys.exit(1)

    ok, result = download(image_url, output_path)
    if not ok:
        print(f"FAILED: {result}")
        sys.exit(1)

    print(output_path)
    log(f"Done. Saved: {output_path} ({result} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--aspect_ratio", default="4:5",
                        help="e.g. 4:5 (Instagram portrait), 1:1, 9:16, 16:9")
    args = parser.parse_args()

    run(args.prompt, args.output, args.aspect_ratio)
