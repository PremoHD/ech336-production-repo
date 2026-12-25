// ECH336 Background Service Worker (Manifest V3)
const PROTOCOL = "ECH336";
const DEFAULT_GATEWAY = "http://127.0.0.1:8080";

chrome.runtime.onInstalled.addListener(() => {
  chrome.storage.local.set({ gatewayUrl: DEFAULT_GATEWAY, protocol: PROTOCOL });
});

chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.type === "INGEST_EVENT") {
    handleIngest(msg.payload).then(sendResponse);
    return true;
  }
  if (msg.type === "GET_STATUS") {
    chrome.storage.local.get(["gatewayUrl", "lastHash"], (data) => {
      sendResponse({ protocol: PROTOCOL, ...data });
    });
    return true;
  }
});

async function handleIngest(payload) {
  const { gatewayUrl } = await chrome.storage.local.get("gatewayUrl");
  const token = crypto.randomUUID();
  try {
    const res = await fetch(`${gatewayUrl}/api/ech/v1/events`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Idempotency-Key": token,
      },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (data.merkle_hash) {
      await chrome.storage.local.set({ lastHash: data.merkle_hash });
    }
    return data;
  } catch (e) {
    return { accepted: false, error: e.message };
  }
}
