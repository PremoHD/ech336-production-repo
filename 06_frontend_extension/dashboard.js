document.addEventListener("DOMContentLoaded", () => {
  chrome.runtime.sendMessage({ type: "GET_STATUS" }, (data) => {
    document.getElementById("status").textContent = JSON.stringify(data, null, 2);
  });
});
