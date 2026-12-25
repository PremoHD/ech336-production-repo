document.getElementById("dash").addEventListener("click", () => chrome.tabs.create({ url: chrome.runtime.getURL("dashboard.html") }));
chrome.storage.local.get("ech_loop_telemetry").then(({ ech_loop_telemetry: t }) => {
  if (t) document.getElementById("status").textContent = `${t.method} ${t.status} (${t.ts})`;
});
