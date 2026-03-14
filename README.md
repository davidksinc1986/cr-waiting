# Accounting Copilot Local (MVP)

Plataforma local para construir un **"robot accounting consultant"** que ayude con cierres, conciliaciones, reportes y preparación de auditorías.

> Enfoque: que tu esposa revise/apruebe y solo corrija excepciones.

## 1) Qué incluye este MVP

- Gestión de cuentas/clientes múltiples (ejemplo: 7 cuentas simultáneas).
- Carga de documentos por cuenta (Excel, PDF, escaneos).
- Catálogo de conectores para QuickBooks, Xero, Xenett y SAP.
- Motor base de conciliaciones con plantillas para:
  - bank
  - ap / ar
  - payroll_tax
  - irs_941
  - month_end_close
- UI web local para visualizar estado.

## 2) Instalación local

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Abrir `http://localhost:8000`.

## 3) Flujo recomendado para operación real

1. Crear cuenta por cliente (`POST /accounts`).
2. Conectar sistema fuente (QuickBooks/Xero/SAP/Xenett).
3. Subir evidencias (estados bancarios, payroll reports, 941 worksheets, invoices).
4. Ejecutar conciliación automática.
5. Revisar excepciones y aprobar ajustes contables.
6. Exportar paquetes de cierre/auditoría.

## 4) Endpoints clave

- `POST /accounts` - Crear cuenta de cliente.
- `GET /accounts` - Listar cuentas.
- `POST /accounts/{account_id}/documents` - Subir archivos.
- `GET /connectors` - Ver guías de conexión.
- `POST /reconciliation` - Correr conciliaciones.

## 5) Instrucciones por sistema (integración API)

## QuickBooks Online

1. Crear app en Intuit Developer.
2. Configurar OAuth2 y redirect URI local.
3. Guardar `client_id`, `client_secret`, `realm_id`.
4. Solicitar scopes contables (transactions/reports).
5. Programar sincronización incremental por fecha de modificación.

## Xero

1. Crear app en Xero Developer.
2. Habilitar OAuth2.
3. Obtener `client_id`, `client_secret`, `tenant_id`.
4. Activar permisos: `accounting.transactions`, `accounting.reports`, `accounting.settings`.
5. Sincronizar contactos, invoices, bank transactions, chart of accounts.

## Xenett

1. Solicitar API key y organization id.
2. Activar webhooks para excepciones/facturas.
3. Mapear reglas de matching con AP ledger.

## SAP S/4HANA

1. Habilitar OData APIs de FI/CO.
2. Crear usuario técnico con mínimos privilegios.
3. Configurar `company_code` y catálogos maestros.
4. Sincronizar GL entries, vendors, customers y cost centers.

## 6) IA recomendada para visión (capturas/scanners)

Para extraer y razonar sobre Excel/PDF/scans/capturas:

- **OpenAI GPT-4.1 / GPT-4o (API)**: análisis multimodal + razonamiento contable.
- **Claude Sonnet (API)**: fuerte en análisis documental largo.
- **Google Gemini 1.5 (API)**: buen rendimiento en documentos extensos.

> Recomendación práctica: iniciar con OpenAI + pipeline OCR.

## Costos estimados (orientativos)

Los costos reales dependen del volumen de tokens/documentos.

- OpenAI API: pago por uso (entrada/salida de tokens e imágenes).
- OCR alternativo:
  - AWS Textract: cobro por página procesada.
  - Azure Form Recognizer: cobro por página/modelo.
  - Google Document AI: cobro por página/procesador.

**Presupuesto inicial sugerido:** USD $100 a $400/mes para operación PYME moderada (varía por volumen).

## 7) Capacidad multi-rol y "clonado"

El modelo de cuentas permite crear múltiples "agentes por cliente" con nombre, estándar contable (GAAP/IFRS) y país.

Siguiente paso recomendado:

- Ejecutar workers por cuenta con cola de tareas (Celery/RQ).
- SLA por cliente (ejemplo: cierres diarios y semana fiscal).
- Memoria por cliente para instrucciones y excepciones frecuentes.

## 8) Qué falta para producción

- Base de datos persistente (PostgreSQL).
- Autenticación y control de acceso por rol.
- Trazabilidad completa (audit logs).
- Validaciones regulatorias por país (ej. Costa Rica: IVA, Hacienda, facturación electrónica).
- Exportación de papeles de trabajo para auditoría externa.

## 9) Ejemplo rápido de uso

```bash
curl -X POST http://localhost:8000/accounts \
  -H 'Content-Type: application/json' \
  -d '{
    "name":"Cliente 1",
    "company":"Empresa Demo",
    "ledger_standard":"GAAP",
    "country":"US"
  }'
```

Luego ejecutar reconciliación `irs_941` con el `account_id` retornado.
