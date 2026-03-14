from app.services.reconciliation import run_reconciliation


def test_941_reconciliation_requires_action():
    result = run_reconciliation("acc-1", "irs_941", "2026-Q1")
    assert result.status == "action_required"
    assert result.issues


def test_month_end_close_ok():
    result = run_reconciliation("acc-1", "month_end_close", "2026-02")
    assert result.status == "ok"
