document.addEventListener("DOMContentLoaded", () => {
  chrome.storage.local.get("gatewayUrl", (data) => {
    document.getElementById("gatewayUrl").value = data.gatewayUrl || "";
  });
  document.getElementById("save").addEventListener("click", () => {
    const url = document.getElementById("gatewayUrl").value;
    chrome.storage.local.set({ gatewayUrl: url });
  });
});
