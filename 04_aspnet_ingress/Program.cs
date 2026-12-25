using System.Security.Cryptography;
using System.Text;
using System.Text.Json;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/health", () => Results.Ok(new {
    status = "ok",
    protocol = "ECH336",
    runtime = ".NET 8",
    mode = "ingress"
}));

app.MapPost("/api/ech/v1/events", async (HttpRequest req) =>
{
    if (!req.Headers.TryGetValue("Idempotency-Key", out var key) || string.IsNullOrEmpty(key))
        return Results.BadRequest(new { detail = "Idempotency-Key header is required" });

    using var reader = new StreamReader(req.Body);
    var body = await reader.ReadToEndAsync();
    var prev = "GENESIS";
    try {
        using var doc = JsonDocument.Parse(body);
        if (doc.RootElement.TryGetProperty("prev_hash", out var ph))
            prev = ph.GetString() ?? "GENESIS";
    } catch { }

    var digest = Convert.ToHexString(
        SHA256.HashData(Encoding.UTF8.GetBytes($"{prev}:{body}"))
    ).ToLowerInvariant();

    return Results.Ok(new {
        accepted = true,
        idempotency_key = key.ToString(),
        merkle_hash = digest,
        timestamp = DateTime.UtcNow.ToString("o")
    });
});

app.Run();
