// ECH336 ASP.NET Ingress client helper
async function ingestToIngress(baseUrl, event, token) {
  const res = await fetch(`${baseUrl}/api/ech/v1/events`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Idempotency-Key": token || crypto.randomUUID(),
    },
    body: JSON.stringify(event),
  });
  return res.json();
}

// Example:
// ingestToIngress("http://localhost:8081", {
//   actor: "JUSTUS.ELLIS", state: "ACTIVE", action: "VERIFY", target: "INGRESS",
//   payload: {}, prev_hash: "GENESIS"
// }).then(console.log);
