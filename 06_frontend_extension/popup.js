document.getElementById("ping").addEventListener("click", async () => {
  const { gatewayUrl } = await chrome.storage.local.get("gatewayUrl");
  try {
    const res = await fetch(`${gatewayUrl}/health`);
    document.getElementById("out").textContent = JSON.stringify(await res.json(), null, 2);
  } catch (e) {
    document.getElementById("out").textContent = e.message;
  }
});
