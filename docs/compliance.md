# Compliance

The compliance engine maps controls to risks and assets across ISO 27001, NIST CSF, and EBIOS RM. Each mapping creates traceability for audits and supports evidence collection through n8n workflows.

```mermaid
flowchart LR
  Controls[Controls] --> Risks[Risks]
  Risks --> Assets[Assets]
  Assets --> Evidence[Evidence repository]
  Evidence --> Audit[Internal and external audits]
```

Supported governance features include RBAC, control ownership, maturity scoring, evidence status, audit logs, exception handling, and compliance dashboard updates.

## Roles

| Role | Responsibility |
| --- | --- |
| RSSI | Owns cyber risk posture and executive reporting |
| GRC Analyst | Maintains controls, risks, evidence, and dashboards |
| SOC Manager | Provides incident and detection context |
| Auditor | Reviews evidence, traceability, and exceptions |
| Platform Admin | Manages secrets, API tokens, n8n credentials, and Docker services |
