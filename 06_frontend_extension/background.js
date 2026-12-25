const SIMPLE_METHODS = new Set(["GET", "HEAD", "POST"]);
const SAFE_HEADERS = new Set(["accept", "accept-language", "content-language", "content-type"]);
const SAFE_CONTENT_TYPES = ["application/x-www-form-urlencoded", "multipart/form-data", "text/plain"];

export function classifyCorsRequest(method, headers = {}) {
  const upper = String(method || "GET").toUpperCase();
  const reasons = [];
  if (!SIMPLE_METHODS.has(upper)) reasons.push(`non_simple_method:${upper}`);
  for (const [k, v] of Object.entries(headers || {})) {
    const lk = k.toLowerCase();
    if (!SAFE_HEADERS.has(lk)) {
      reasons.push(`unsafe_header:${lk}`);
    } else if (lk === "content-type") {
      const lv = String(v || "").toLowerCase().trim();
      if (!SAFE_CONTENT_TYPES.some((t) => lv === t || lv.startsWith(`${t};`))) {
        reasons.push(`unsafe_content_type:${v}`);
      }
    }
  }
  return { isSimple: reasons.length === 0, method: upper, reasons };
}

chrome.runtime.onInstalled.addListener(() => {
  chrome.storage.local.set({ protocol: "ECH336", version: "3.3.6" });
});

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  if (msg?.type === "ECH_GATEWAY_REQUEST") {
    handleGateway(msg.payload).then(sendResponse);
    return true;
  }
  return false;
});

async function handleGateway(payload = {}) {
  const { gatewayUrl, handshakeToken } = await chrome.storage.local.get(["gatewayUrl", "handshakeToken"]);
  const url = gatewayUrl || "http://127.0.0.1:8080/health";
  const method = (payload.method || "GET").toUpperCase();
  const headers = { ...(payload.headers || {}) };
  if (handshakeToken) headers["Authorization"] = `Bearer ${handshakeToken}`;
  const cors = classifyCorsRequest(method, headers);
  const token = crypto.randomUUID();
  try {
    const init = { method, headers: { ...headers, "Idempotency-Key": token } };
    if (payload.body && method !== "GET" && method !== "HEAD") {
      init.body = typeof payload.body === "string" ? payload.body : JSON.stringify(payload.body);
      if (!headers["content-type"]) init.headers["Content-Type"] = "application/json";
    }
    const res = await fetch(url, init);
    const text = await res.text();
    let data;
    try { data = JSON.parse(text); } catch { data = { raw: text }; }
    const telemetry = { method, status: res.status, ts: new Date().toISOString(), cors };
    await chrome.storage.local.set({ ech_loop_telemetry: telemetry });
    return { ok: res.ok, status: res.status, data, telemetry };
  } catch (e) {
    return { ok: false, error: String(e), cors };
  }
}
