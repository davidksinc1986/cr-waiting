from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class AccountCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    company: str = Field(min_length=2, max_length=120)
    ledger_standard: Literal["GAAP", "IFRS"]
    country: str = Field(min_length=2, max_length=60)


class Account(BaseModel):
    id: str
    name: str
    company: str
    ledger_standard: str
    country: str
    created_at: datetime


class ReconciliationRequest(BaseModel):
    account_id: str
    reconciliation_type: Literal[
        "bank",
        "ap",
        "ar",
        "payroll_tax",
        "irs_941",
        "month_end_close",
    ]
    period: str = Field(description="Formato sugerido: YYYY-MM")


class ReconciliationIssue(BaseModel):
    severity: Literal["low", "medium", "high"]
    reason: str
    recommendation: str


class ReconciliationResult(BaseModel):
    account_id: str
    reconciliation_type: str
    period: str
    status: Literal["ok", "warning", "action_required"]
    summary: str
    issues: list[ReconciliationIssue]


class Connector(BaseModel):
    id: str
    name: str
    category: str
    setup_summary: str
    required_credentials: list[str]
    docs_url: str
