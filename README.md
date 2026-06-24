# GRC-Automation-n8n

![License](https://img.shields.io/badge/license-MIT-green.svg)
![n8n](https://img.shields.io/badge/orchestration-n8n-ff6d5a.svg)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688.svg)
![Security](https://img.shields.io/badge/domain-GRC%20Automation-blue.svg)
![Status](https://img.shields.io/badge/status-lab%20ready-orange.svg)

Enterprise-grade Governance, Risk, and Compliance automation platform for RSSI, GRC analysts, SOC managers, and security teams. The repository demonstrates how n8n workflows, Python services, FastAPI endpoints, Grafana dashboards, and CISO Assistant style integrations can automate security governance activities from asset inventory to executive reporting.

## Features

- JSON-based enterprise data simulation for assets, risks, vulnerabilities, incidents, controls, and threats.
- Exportable n8n workflows for ingestion, risk calculation, ISO 27001 mapping, EBIOS RM processing, ATT&CK mapping, dashboard updates, and weekly RSSI reporting.
- Python modules with typed, object-oriented skeletons for automation engines.
- FastAPI facade with token authentication and endpoints for assets, risks, controls, imports, and risk calculation.
- Grafana dashboard JSON for risk heatmaps, compliance score, vulnerability status, EBIOS scenarios, MITRE ATT&CK coverage, and asset criticality.
- Security-by-design documentation covering RBAC, audit logging, secrets management, least privilege, and API authentication.

## Architecture

```mermaid
flowchart LR
  Data[JSON data sources] --> N8N[n8n workflow orchestration]
  N8N --> API[FastAPI GRC API]
  API --> Engines[Python automation engines]
  Engines --> Postgres[(PostgreSQL)]
  Postgres --> Grafana[Grafana dashboards]
  Engines --> CISO[CISO Assistant mock REST API]
  N8N --> Evidence[Audit evidence and reports]
```

## Installation

1. Copy `.env.example` to `.env` and replace the default secrets.
2. Start the stack with `docker compose up -d`.
3. Import workflow JSON files from `workflows/` into n8n.
4. Import dashboard JSON files from `dashboards/` into Grafana.
5. Query the API with `Authorization: Bearer <API_TOKEN>`.

## Workflows

The repository includes ten realistic n8n workflow exports:

- Asset Import
- Vulnerability Import
- Incident Processing
- Risk Calculation
- ISO 27001 Mapping
- EBIOS RM Processing
- MITRE ATT&CK Mapping
- Compliance Dashboard Update
- Weekly RSSI Report
- Executive Dashboard Generation

## Dashboards

Grafana dashboard definitions cover risk heatmap, compliance score, vulnerability status, EBIOS scenarios, MITRE ATT&CK coverage, and asset criticality.

## Screenshots

The `screenshots/` folder describes realistic visual proof points for n8n workflows, Grafana dashboards, risk matrices, compliance dashboards, and CISO Assistant views. Replace the placeholders with deployment screenshots when running the stack.

## Roadmap

- v1.0: JSON data simulation and workflow architecture.
- v1.5: REST API ingestion and normalized GRC objects.
- v2.0: CISO Assistant integration.
- v2.5: Nessus, GLPI, Jira, CMDB, and ServiceNow connectors.
- v3.0: AI-assisted risk analysis and control recommendation.

## Contributing

Contributions should preserve professional GRC vocabulary, keep data examples realistic, and include documentation updates for every new workflow or integration.
