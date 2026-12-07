#!/usr/bin/env python3
"""Small helper for the makemeshes API. Standard library only.

  python makemeshes.py trial
  python makemeshes.py generate mesh "small dragon figurine, round base"
  python makemeshes.py generate print "cute owl figurine" --height-mm 80
  python makemeshes.py job JOB_ID [--wait]

The key is read from the MAKEMESHES_API_KEY environment variable. `trial` prints a new
key once; save it yourself. Nothing is written to disk by this script.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE = os.environ.get("MAKEMESHES_BASE", "https://makemeshes.com").rstrip("/")


def call(method, path, body=None, key=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "makemeshes-skill/1.0")
    if key:
        req.add_header("Authorization", "Bearer " + key)
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            return res.status, json.loads(res.read() or b"{}")
    except urllib.error.HTTPError as err:
        try:
            return err.code, json.loads(err.read() or b"{}")
        except ValueError:
            return err.code, {"error": "non-json response"}


def need_key():
    key = os.environ.get("MAKEMESHES_API_KEY", "").strip()
    if not key:
        print("No API key. Run `trial` or sign in at https://makemeshes.com/account to make one, "
              "then set MAKEMESHES_API_KEY.", file=sys.stderr)
        sys.exit(2)
    return key


def main():
    ap = argparse.ArgumentParser(description="makemeshes API helper")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("trial", help="open a free trial and print the API key and claim URL")
    g = sub.add_parser("generate", help="queue a job")
    g.add_argument("type", choices=["mesh", "print", "sprite", "texture", "image"])
    g.add_argument("prompt")
    g.add_argument("--height-mm", type=float, help="print only: height in mm (5 to 500)")
    g.add_argument("--source-job-id", help="print only: a finished mesh job")
    j = sub.add_parser("job", help="check a job")
    j.add_argument("job_id")
    j.add_argument("--wait", action="store_true", help="poll until complete or failed")
    a = ap.parse_args()

    if a.cmd == "trial":
        status, out = call("POST", "/api/v1/trial/start", {})
        print(json.dumps(out, indent=2))
        return 0 if status < 400 else 1

    key = need_key()
    if a.cmd == "generate":
        body = {"type": a.type, "prompt": a.prompt}
        if a.source_job_id:
            body["source_job_id"] = a.source_job_id
        if a.height_mm is not None:
            body["params"] = {"heightMm": a.height_mm}
        status, out = call("POST", "/api/v1/jobs", body, key)
        print(json.dumps(out, indent=2))
        return 0 if status < 400 else 1

    while True:
        status, out = call("GET", "/api/v1/jobs/" + a.job_id, None, key)
        job = out.get("job", out)
        state = job.get("status") if isinstance(job, dict) else None
        if not a.wait or status >= 400 or state in ("complete", "failed"):
            print(json.dumps(out, indent=2))
            return 0 if status < 400 else 1
        time.sleep(5)


if __name__ == "__main__":
    sys.exit(main())