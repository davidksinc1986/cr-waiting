from __future__ import annotations

from app.schemas import Connector


CONNECTORS: list[Connector] = [
    Connector(
        id="quickbooks_online",
        name="QuickBooks Online",
        category="Accounting",
        setup_summary=(
            "Crea una app en Intuit Developer, habilita OAuth2, define redirect URI local "
            "(ej. http://localhost:8000/callback), y conecta company_id + realm_id."
        ),
        required_credentials=["client_id", "client_secret", "realm_id"],
        docs_url="https://developer.intuit.com/app/developer/qbo/docs/develop",
    ),
    Connector(
        id="xero",
        name="Xero",
        category="Accounting",
        setup_summary=(
            "Registra app en Xero Developer, habilita OAuth2 y permisos accounting.transactions, "
            "accounting.reports y accounting.settings."
        ),
        required_credentials=["client_id", "client_secret", "tenant_id"],
        docs_url="https://developer.xero.com/documentation/",
    ),
    Connector(
        id="xenett",
        name="Xenett",
        category="AP Automation",
        setup_summary=(
            "Solicita API key a soporte de Xenett, define webhooks para facturas y excepciones "
            "de auditoría."
        ),
        required_credentials=["api_key", "organization_id"],
        docs_url="https://www.xenett.com/",
    ),
    Connector(
        id="sap",
        name="SAP S/4HANA",
        category="ERP",
        setup_summary=(
            "Habilita SAP OData services para FI/CO, crea usuario técnico y limita permisos por "
            "sociedad y centro de costo."
        ),
        required_credentials=["base_url", "username", "password", "company_code"],
        docs_url="https://api.sap.com/",
    ),
]


def list_connectors() -> list[Connector]:
    return CONNECTORS
