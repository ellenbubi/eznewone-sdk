"""Minimal EZNEWONE chat completion (stdlib only)."""
import json
import os
import urllib.request

BASE = "https://eznewone-gateway.daytime.workers.dev/v1"
KEY = os.environ["EZNEWONE_API_KEY"]


def api(method, path, payload=None, extra_headers=None):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode() if payload else None,
        headers={"Authorization": f"Bearer {KEY}", **(extra_headers or {})},
        method=method,
    )
    if payload:
        req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


print("models:", [m["id"] for m in api("GET", "/models")["data"]][:8])
print("credits:", api("GET", "/credits"))
body = api("POST", "/chat/completions", {
    "model": "ezn-echo",  # list /v1/models for current ids
    "messages": [{"role": "user", "content": "Say OK."}],
})
print("reply:", body["choices"][0]["message"]["content"])
