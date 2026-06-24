# Risk Model

The platform uses a classic GRC model: `Risk = Impact x Likelihood`. Impact and likelihood are scored from 1 to 5. Scores are translated into Low, Medium, High, and Critical ratings.

```mermaid
flowchart LR
  Asset[Business asset] --> Threat[Threat scenario]
  Threat --> Vulnerability[Vulnerability or control gap]
  Vulnerability --> Score[Impact x Likelihood]
  Score --> Treatment[Accept, mitigate, transfer, avoid]
  Treatment --> Evidence[Audit evidence]
```

| Score | Rating | Expected response |
| --- | --- | --- |
| 1-5 | Low | Monitor or accept |
| 6-11 | Medium | Reduce through planned action |
| 12-19 | High | Formal treatment plan |
| 20-25 | Critical | Immediate executive review |

## Risk Processing

```mermaid
sequenceDiagram
  participant Analyst
  participant n8n
  participant RiskEngine
  participant API
  participant Dashboard
  Analyst->>n8n: Validate input records
  n8n->>RiskEngine: Calculate score
  RiskEngine->>API: Return rating and treatment priority
  API->>Dashboard: Publish updated risk posture
```
