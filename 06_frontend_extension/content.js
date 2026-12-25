// ECH336 Content Script
(function () {
  const PROTOCOL = "ECH336";
  window.addEventListener("message", (event) => {
    if (event.source !== window) return;
    if (event.data && event.data.type === "ECH_INGEST") {
      chrome.runtime.sendMessage(
        { type: "INGEST_EVENT", payload: event.data.payload },
        (response) => {
          window.postMessage({ type: "ECH_RESPONSE", response }, "*");
        }
      );
    }
  });
})();
