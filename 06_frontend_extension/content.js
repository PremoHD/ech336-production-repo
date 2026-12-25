(() => {
  window.addEventListener("message", (event) => {
    if (event.source !== window || event.origin !== window.location.origin) return;
    if (event.data?.source !== "ECH_PAGE" || !event.data?.requestId) return;
    chrome.runtime.sendMessage({ type: "ECH_GATEWAY_REQUEST", payload: event.data.payload }, (response) => {
      window.postMessage({ source: "ECH_EXTENSION", requestId: event.data.requestId, response }, window.location.origin);
    });
  });
})();
