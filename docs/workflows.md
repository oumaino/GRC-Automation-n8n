# Workflows

The `workflows/` directory contains exportable n8n JSON files. Each workflow follows the same enterprise pattern: trigger, data loading, Python processing, API update, and evidence generation.

```mermaid
sequenceDiagram
  participant Trigger
  participant n8n
  participant Python
  participant API
  participant Dashboard
  Trigger->>n8n: Scheduled or manual execution
  n8n->>Python: Normalize and enrich data
  Python->>API: Submit controlled GRC object
  API->>Dashboard: Publish metrics
  API->>n8n: Return status and evidence ID
```

Workflows included: asset import, vulnerability import, incident processing, risk calculation, ISO 27001 mapping, EBIOS RM processing, MITRE ATT&CK mapping, compliance dashboard update, weekly RSSI report, and executive dashboard generation.
