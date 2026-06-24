# Security Features

This repository models security-by-design controls expected in an enterprise GRC automation platform.

- RBAC separates RSSI, GRC analyst, SOC manager, auditor, and administrator responsibilities.
- API authentication uses bearer tokens configured through environment variables.
- Secrets are excluded from the repository and represented through `.env.example`.
- n8n credentials should be stored in n8n credential storage, not embedded in workflow JSON.
- Audit logs should capture workflow execution, imported records, control changes, and risk rating changes.
- Containers mount datasets and workflows as read-only where possible.
- Future integrations should use least privilege service accounts and scoped API tokens.
