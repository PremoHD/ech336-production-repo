document.getElementById("probe").addEventListener("click", async () => {
  const res = await chrome.runtime.sendMessage({ type: "ECH_GATEWAY_REQUEST", payload: { method: "GET" } });
  document.getElementById("out").textContent = JSON.stringify(res, null, 2);
});
