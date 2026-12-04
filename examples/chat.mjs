// Minimal EZNEWONE chat completion (Node 18+, no deps).
const BASE = "https://eznewone-gateway.daytime.workers.dev/v1";
const KEY = process.env.EZNEWONE_API_KEY;

async function api(method, path, payload) {
  const res = await fetch(BASE + path, {
    method,
    headers: { Authorization: `Bearer ${KEY}`, "Content-Type": "application/json" },
    body: payload ? JSON.stringify(payload) : undefined,
  });
  if (!res.ok) throw new Error(`${method} ${path}: ${res.status} ${await res.text()}`);
  return res.json();
}

const models = await api("GET", "/models");
console.log("models:", models.data.slice(0, 8).map((m) => m.id));
console.log("credits:", await api("GET", "/credits"));
const body = await api("POST", "/chat/completions", {
  model: "ezn-echo", // list /v1/models for current ids
  messages: [{ role: "user", content: "Say OK." }],
});
console.log("reply:", body.choices[0].message.content);
