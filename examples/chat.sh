#!/usr/bin/env bash
# Minimal EZNEWONE chat completion. Needs: EZNEWONE_API_KEY=ezn_...
set -u
BASE="https://eznewone-gateway.daytime.workers.dev/v1"
: "${EZNEWONE_API_KEY:?set EZNEWONE_API_KEY first}"
curl -s --max-time 30 -H "Authorization: Bearer $EZNEWONE_API_KEY" "$BASE/models" | head -c 400; echo
curl -s --max-time 30 -H "Authorization: Bearer $EZNEWONE_API_KEY" "$BASE/credits"; echo
curl -s --max-time 60 -H "Authorization: Bearer $EZNEWONE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model":"ezn-echo","messages":[{"role":"user","content":"Say OK."}]}' \
  "$BASE/chat/completions"; echo
