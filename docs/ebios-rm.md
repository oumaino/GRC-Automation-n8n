# EBIOS RM

The EBIOS RM engine models strategic scenarios, threat sources, feared events, operational scenarios, and security measures. In this repository, JSON threat records simulate workshop outputs and map them to risks, controls, assets, and RSSI reporting.

```mermaid
flowchart TD
  Workshop[Risk workshop] --> Feared[Feared events]
  Feared --> Strategic[Strategic scenarios]
  Strategic --> Operational[Operational scenarios]
  Operational --> Measures[Security measures]
  Measures --> Residual[Residual risk review]
```

The target workflow is suitable for internship demonstration, internal security awareness, and future connection to CISO Assistant risk libraries.
