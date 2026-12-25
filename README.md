# ECH336 / ECH.OS Production Repository

Unified, production-structured repository consolidating the **ECHverse / ECH336** clearinghouse architecture, Manifest V3 extension front end, FastAPI external-origin telemetry gateway, ASP.NET Core 8 / IIS ingress, and deterministic SHA-256 Merkle-chained event ledger.

## Security & Boundary Rules
- **No hardcoded secrets:** Private keys (e.g., `elliscare.work.gd.key`), bearer tokens, and registrar credentials are excluded and must be injected via environment variables or a secret manager.
- **External-origin telemetry:** Telemetry routing targets `worldwideweb.server.backend` with explicit loopback/private-origin guards in non-local production mode.
- **Reconciliation boundary:** Local append-only WAL/SQLite logs record outgoing audit events; external depository and settlement postings remain externally reconciled.

## Repository Layout
- `01_manifests/consolidated_master_manifest.json` — Entity identifiers, DNS/port map, and audit metadata.
- `02_config_and_routing/` — CORS profiles, route rules, and agent configuration (`localAgentEnabled: false`).
- `03_backend_fastapi/` — FastAPI gateway (`app_main.py`) and dependencies (`requirements.txt`).
- `04_aspnet_ingress/` — .NET 8 Web API (`Program.cs`, `EchIngressApi.csproj`, `web.config`, `deploy_iis.ps1`, WAL seed).
- `05_kernel_and_cli/` — Quad-Frame parser, append-only Merkle ledger, and `echctl` CLI.
- `06_frontend_extension/` — Chrome Manifest V3 extension (`manifest.json`, `background.js`, `content.js`, `popup.*`, `options.*`, `dashboard.*`, `ui.css`).
- `07_ops_and_deploy/` — `Dockerfile`, `docker-compose.yml`, `systemd` unit/timer, and `.env.example`.
- `tests/` — Unit tests for Merkle chaining, rollback, CORS classification, and Quad-Frame parsing.
- `docs/INSTALLATION.md` — Developer mode extension setup and gateway verification.
