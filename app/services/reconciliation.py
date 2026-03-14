from __future__ import annotations

from app.schemas import ReconciliationIssue, ReconciliationResult


def _templates(reconciliation_type: str) -> tuple[str, list[ReconciliationIssue], str]:
    if reconciliation_type == "bank":
        issues = [
            ReconciliationIssue(
                severity="medium",
                reason="Hay movimientos en banco sin contraparte contable.",
                recommendation="Importar estado bancario y mapear reglas de conciliación automática.",
            )
        ]
        return (
            "warning",
            issues,
            "Se detectaron diferencias entre libro mayor y estado bancario.",
        )

    if reconciliation_type == "payroll_tax":
        issues = [
            ReconciliationIssue(
                severity="high",
                reason="La base imponible de payroll no coincide con ledger de gastos de nómina.",
                recommendation="Revisar mapeo de códigos de nómina y retenciones federales/estatales.",
            )
        ]
        return (
            "action_required",
            issues,
            "Se requiere corrección antes del cierre por discrepancia de payroll tax.",
        )

    if reconciliation_type == "irs_941":
        issues = [
            ReconciliationIssue(
                severity="high",
                reason="Totales de Form 941 (líneas de wages y federal tax withheld) no cuadran.",
                recommendation="Comparar quarter payroll register vs 941 worksheet y generar ajuste JE.",
            )
        ]
        return (
            "action_required",
            issues,
            "Riesgo de presentación incorrecta en Form 941.",
        )

    return (
        "ok",
        [],
        "No se detectaron diferencias críticas en la plantilla seleccionada.",
    )


def run_reconciliation(account_id: str, reconciliation_type: str, period: str) -> ReconciliationResult:
    status, issues, summary = _templates(reconciliation_type)
    return ReconciliationResult(
        account_id=account_id,
        reconciliation_type=reconciliation_type,
        period=period,
        status=status,
        summary=summary,
        issues=issues,
    )
