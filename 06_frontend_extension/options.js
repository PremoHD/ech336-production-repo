document.getElementById("save").addEventListener("click", async () => {
  const gatewayUrl = document.getElementById("url").value.trim();
  const handshakeToken = document.getElementById("token").value.trim();
  const origin = `${new URL(gatewayUrl).origin}/*`;
  const granted = await chrome.permissions.request({ origins: [origin] });
  if (!granted) { document.getElementById("msg").textContent = "Permission denied"; return; }
  await chrome.storage.local.set({ gatewayUrl, handshakeToken });
  document.getElementById("msg").textContent = "Saved & bound.";
});
