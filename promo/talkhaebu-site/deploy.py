#!/usr/bin/env python3
"""Cloudflare Pages Direct Upload for the talkhaebu project.

Usage: python3 deploy.py <branch> <commit_message>
  branch "main" = production; anything else = preview deployment.
Token: env CLOUDFLARE_PAGES_DEPLOY_TOKEN (never printed).
"""
import base64
import json
import mimetypes
import os
import sys
import time

import blake3
import requests

ACCT = "ad2a6613dc06e4528d90fe3dcd658fb7"
PROJECT = "talkhaebu"
STAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
API = "https://api.cloudflare.com/client/v4"
FILES = [
    "index.html", "thanks.html", "llms.txt", "robots.txt",
    "sitemap.xml", "og.jpg", "guide/guide.webp",
]

branch = sys.argv[1] if len(sys.argv) > 1 else "main"
commit_message = sys.argv[2] if len(sys.argv) > 2 else "Direct upload: talkhaebu free-sample modal"

token = os.environ["CLOUDFLARE_PAGES_DEPLOY_TOKEN"]
api_headers = {"Authorization": f"Bearer {token}"}


def die(msg, resp=None):
    print("ERROR:", msg)
    if resp is not None:
        print("HTTP", resp.status_code, resp.text[:800])
    sys.exit(1)


files = []
for rel in FILES:
    full = os.path.join(STAGE, rel)
    with open(full, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode("ascii")
    ext = os.path.splitext(rel)[1].lstrip(".")
    key = blake3.blake3(b64.encode("ascii") + ext.encode("ascii")).hexdigest()[:32]
    ctype = mimetypes.guess_type(rel)[0] or "application/octet-stream"
    if rel.endswith(".svg"):
        ctype = "image/svg+xml"
    elif rel.endswith(".txt"):
        ctype = "text/plain; charset=utf-8"
    elif rel.endswith(".xml"):
        ctype = "application/xml"
    elif rel.endswith(".webp"):
        ctype = "image/webp"
    elif rel.endswith(".jpg"):
        ctype = "image/jpeg"
    elif rel.endswith(".html"):
        ctype = "text/html; charset=utf-8"
    files.append({"path": "/" + rel, "rel": rel, "key": key, "b64": b64, "ctype": ctype, "size": len(data)})

manifest = {f["path"]: f["key"] for f in files}
print(f"branch={branch} files={len(files)} total_bytes={sum(f['size'] for f in files)}")
for f in files:
    print(f"  {f['path']:<24} {f['size']:>9} {f['key']} {f['ctype']}")

r = requests.get(f"{API}/accounts/{ACCT}/pages/projects/{PROJECT}/upload-token", headers=api_headers, timeout=60)
if r.status_code != 200 or not r.json().get("success"):
    die("upload-token failed", r)
jwt_headers = {"Authorization": f"Bearer {r.json()['result']['jwt']}"}
print("upload-token: ok")

hashes = [f["key"] for f in files]
r = requests.post(f"{API}/pages/assets/check-missing", headers=jwt_headers, json={"hashes": hashes}, timeout=60)
if r.status_code != 200 or not r.json().get("success"):
    die("check-missing failed", r)
missing = set(r.json()["result"])
print(f"check-missing: {len(missing)} of {len(set(hashes))} missing")

uploaded = 0
for f in files:
    if f["key"] not in missing:
        continue
    body = [{
        "key": f["key"], "value": f["b64"],
        "metadata": {"contentType": f["ctype"]}, "base64": True,
    }]
    for attempt in (1, 2, 3):
        rr = requests.post(f"{API}/pages/assets/upload", headers=jwt_headers, json=body, timeout=180)
        if rr.status_code == 200 and rr.json().get("success"):
            res = rr.json().get("result") or {}
            if res.get("unsuccessful_keys"):
                print(f"  upload unsuccessful: {f['rel']} -> {res['unsuccessful_keys']}")
                time.sleep(2)
                continue
            uploaded += 1
            print(f"  uploaded {f['rel']} ({f['size']} bytes)")
            break
        print(f"  upload attempt {attempt} failed for {f['rel']}: HTTP {rr.status_code} {rr.text[:200]}")
        time.sleep(2)
    else:
        die("upload failed")
print(f"uploaded={uploaded}")

r = requests.post(f"{API}/pages/assets/upsert-hashes", headers=jwt_headers, json={"hashes": hashes}, timeout=60)
if r.status_code != 200 or not r.json().get("success"):
    die("upsert-hashes failed", r)
print("upsert-hashes: ok")

mj = json.dumps(manifest, ensure_ascii=False, separators=(",", ":"))
files_form = {
    "manifest": (None, mj),
    "branch": (None, branch),
    "commit_message": (None, commit_message),
    "commit_dirty": (None, "false"),
}
r = requests.post(f"{API}/accounts/{ACCT}/pages/projects/{PROJECT}/deployments",
                  headers=api_headers, files=files_form, timeout=120)
print("deploy HTTP", r.status_code)
if r.status_code != 200 or not r.json().get("success"):
    die("create deployment failed", r)
dep = r.json()["result"]
print("DEPLOYMENT:", json.dumps({
    "id": dep.get("id"), "url": dep.get("url"), "aliases": dep.get("aliases"),
    "environment": dep.get("environment"), "created_on": dep.get("created_on"),
    "latest_stage": dep.get("latest_stage"),
}, ensure_ascii=False))
