# Installation Guide

1. Extract `ech336-production-repo.zip`.
2. **Chrome Extension (MV3):** Open `chrome://extensions/`, enable **Developer mode**, click **Load unpacked**, and select `06_frontend_extension/`.
3. **FastAPI Gateway:** `pip install -r 03_backend_fastapi/requirements.txt && uvicorn 03_backend_fastapi.app_main:app --port 8080`.
4. **ASP.NET Core / IIS:** Run `04_aspnet_ingress/deploy_iis.ps1` on Windows Server with `AspNetCoreModuleV2`.
5. **CLI Ledger:** `python3 05_kernel_and_cli/ech_ledger.py inject "ECH336|ACTIVE|VERIFY|LEDGER"`.
