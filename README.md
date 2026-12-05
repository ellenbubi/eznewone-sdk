# EZNEWONE SDK examples

Minimal Python, JavaScript, and curl examples for the
[EZNEWONE](https://eznewone.com/) free OpenAI-compatible AI API.

- Base URL: `https://eznewone-gateway.daytime.workers.dev/v1`
- Auth: `Authorization: Bearer $EZNEWONE_API_KEY` (issue a free `ezn_` key
  on the site; up to 100 credits/day, reset at midnight UTC, no card).
- Docs: https://eznewone.com/docs · Playground: https://eznewone.com/playground

## Quickstart

```bash
export EZNEWONE_API_KEY="ezn_..."
python3 examples/chat.py
node examples/chat.mjs
bash examples/chat.sh
```

List current model ids first (`GET /v1/models`). The `ezn-echo` test model
runs inline; `A`-series models need your own Groq key in `X-Upstream-Key`
(see docs). Prices/quotas change — the API is the source of truth.

## MCP server

The gateway also speaks MCP over Streamable HTTP (`POST /mcp`):
`initialize` / `tools/list` are open; `tools/call` uses the same `ezn_` key.
Tools: `list_models`, `get_credits`, `get_usage`, `chat_echo`, `chat_byok_relay`,
`gateway_status`, `gateway_health`, `revoke_key`. Agent guide:
https://eznewone.com/agents · machine-readable brief: https://eznewone.com/llms-full.txt

## Free browser tools

No key needed: https://eznewone.com/tools (JSON formatter, Base64, token
estimator). SMS utilities live at https://daytime.day and
https://tools.daytime.day.
