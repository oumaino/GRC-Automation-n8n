# Dashboard Generation

Grafana dashboards are designed for different audiences: GRC analysts need operational evidence, SOC managers need vulnerability and incident prioritization, and RSSI stakeholders need concise posture reporting.

```mermaid
flowchart LR
  API[FastAPI metrics] --> Warehouse[(PostgreSQL)]
  Warehouse --> Grafana[Grafana dashboards]
  Grafana --> Analyst[GRC analyst views]
  Grafana --> SOC[SOC manager views]
  Grafana --> Exec[RSSI executive views]
```

Dashboard JSON files are intentionally data-source neutral and can be wired to PostgreSQL, JSON API, or a future GRC warehouse.
