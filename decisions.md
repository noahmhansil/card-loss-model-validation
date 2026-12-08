# Decision log

## 2026-12-07: Portfolio choice
- Decision: Model credit card charge-offs
- Alternatives: Mortgage defaults, fraud detection
- Why: [your reason]
- Risk: [what could be wrong with this choice]

## 2026-12-07: Data sources
- chargeoffs.csv: FRED CORCCACBS, seasonally adjusted, annualized, net of recoveries
- macro_*.csv: Federal Reserve 2026 final stress test scenarios (domestic)
- Why seasonally adjusted: [your reason]
- Risk: FRED revises past values, so a later download may not match