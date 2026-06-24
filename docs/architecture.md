# Architecture

GRC-Automation-n8n is organized as a modular security automation platform. n8n handles orchestration, Python modules perform domain processing, FastAPI exposes controlled endpoints, PostgreSQL stores normalized objects, and Grafana presents operational and executive metrics.

```mermaid
flowchart TB
  subgraph Sources
    JSON[JSON simulation files]
    Future[Future connectors: AD, CMDB, Jira, GLPI, Nessus, ServiceNow]
  end
  subgraph Orchestration
    N8N[n8n workflows]
  end
  subgraph Services
    API[FastAPI]
    Risk[Risk engine]
    Compliance[Compliance mapper]
    Attack[ATT&CK mapper]
    EBIOS[EBIOS RM engine]
  end
  subgraph Presentation
    Grafana[Grafana dashboards]
    Reports[RSSI and executive reports]
  end
  JSON --> N8N
  Future --> N8N
  N8N --> API
  API --> Risk
  API --> Compliance
  API --> Attack
  API --> EBIOS
  API --> Grafana
  API --> Reports
```

Security controls include bearer-token API authentication, environment-based secrets, least privilege container permissions, audit evidence generation, and role separation between RSSI, GRC analyst, SOC manager, auditor, and platform administrator.

## Data Flow

```mermaid
flowchart LR
  Source[Enterprise source or JSON file] --> Ingest[n8n ingestion workflow]
  Ingest --> Normalize[Python normalization]
  Normalize --> Validate[Schema and ownership checks]
  Validate --> Store[(PostgreSQL)]
  Store --> Metrics[Dashboard metrics]
  Store --> Evidence[Audit evidence]
```
