from __future__ import annotations

from datetime import datetime
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.schemas import Account, AccountCreate, ReconciliationRequest
from app.services.connectors import list_connectors
from app.services.reconciliation import run_reconciliation

app = FastAPI(title="Accounting Copilot Local", version="0.1.0")
templates = Jinja2Templates(directory="app/templates")

accounts: dict[str, Account] = {}
BASE_UPLOADS = Path("data/uploads")
BASE_UPLOADS.mkdir(parents=True, exist_ok=True)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "connectors": list_connectors(),
            "accounts": list(accounts.values()),
        },
    )


@app.post("/accounts", response_model=Account)
def create_account(payload: AccountCreate):
    account_id = str(uuid4())
    account = Account(id=account_id, created_at=datetime.utcnow(), **payload.model_dump())
    accounts[account_id] = account
    return account


@app.get("/accounts", response_model=list[Account])
def get_accounts():
    return list(accounts.values())


@app.post("/accounts/{account_id}/documents")
def upload_document(account_id: str, file: UploadFile = File(...)):
    if account_id not in accounts:
        raise HTTPException(status_code=404, detail="Cuenta no encontrada")

    destination_dir = BASE_UPLOADS / account_id
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination_file = destination_dir / file.filename

    with destination_file.open("wb") as fh:
        fh.write(file.file.read())

    return {
        "account_id": account_id,
        "filename": file.filename,
        "stored_at": str(destination_file),
        "message": "Documento cargado. Listo para extracción OCR/IA.",
    }


@app.get("/connectors")
def connectors():
    return list_connectors()


@app.post("/reconciliation")
def reconcile(payload: ReconciliationRequest):
    if payload.account_id not in accounts:
        raise HTTPException(status_code=404, detail="Cuenta no encontrada")

    return run_reconciliation(
        account_id=payload.account_id,
        reconciliation_type=payload.reconciliation_type,
        period=payload.period,
    )
