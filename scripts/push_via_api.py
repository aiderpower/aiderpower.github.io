#!/usr/bin/env python3
"""Push the site to GitHub via Contents API, bypassing the blocked git/HTTPS endpoint.

Only api.github.com is reachable here; github.com git/web transport is DNS-polluted.
The Contents API works on an empty repository (unlike the Git Data API), so it is
used to seed the first commit file by file. Files smaller than 1 MB are written in
a single PUT per file; GitHub batches them into commits automatically.

Usage:
    GITHUB_TOKEN=ghp_xxx python3 scripts/push_via_api.py
"""

import base64
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

OWNER = "aiderpower"
REPO = "aiderpower.github.io"
BRANCH = "main"
ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.github.com"

TOKEN = os.environ.get("GITHUB_TOKEN")
if not TOKEN:
    sys.exit("ERROR: set GITHUB_TOKEN env var first")

files = [f for f in subprocess.check_output(
    ["git", "ls-files"], cwd=ROOT, text=True
).splitlines() if f.strip()]
print(f"Uploading {len(files)} files to {OWNER}/{REPO}@{BRANCH}")


def api(path, method="GET", payload=None, retries=3):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        f"{API}{path}",
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "genset-seo-deploy",
        },
    )
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:400]
            if e.code in (404, 409) and method == "GET":
                return None
            if e.code in (429, 500, 502, 503) and attempt < retries - 1:
                time.sleep(2 * (attempt + 1))
                continue
            sys.exit(f"API error {e.code} on {method} {path}: {body}")
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(2 * (attempt + 1))
                continue
            sys.exit(f"Request failed on {method} {path}: {e}")


ok = 0
for i, rel in enumerate(files, 1):
    path = ROOT / rel
    content = path.read_bytes()
    if len(content) > 1_000_000:
        print(f"  SKIP (too large): {rel}")
        continue
    # URL-encode the path (handles non-ASCII filenames), keeping path separators.
    api_path = urllib.parse.quote(rel, safe="/")
    # Updating an existing file requires its blob sha; creating a new one must omit it.
    existing = api(f"/repos/{OWNER}/{REPO}/contents/{api_path}?ref={BRANCH}", "GET")
    payload = {
        "message": f"Update {rel}",
        "content": base64.b64encode(content).decode(),
        "branch": BRANCH,
    }
    if isinstance(existing, dict) and existing.get("sha"):
        payload["sha"] = existing["sha"]
    api(f"/repos/{OWNER}/{REPO}/contents/{api_path}", "PUT", payload)
    ok += 1
    if i % 10 == 0 or i == len(files):
        print(f"  uploaded {i}/{len(files)}")

print(f"Done: {ok}/{len(files)} files pushed")
print(f"Verify: https://api.github.com/repos/{OWNER}/{REPO}/contents/")
