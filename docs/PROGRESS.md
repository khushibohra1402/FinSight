# Progress

- **Position:** Phase 1, Week 2, Day 5
- **Built (AI-assisted):** project setup, amount validation, Transaction, Account, balance and expense totals, ADR 0001
- **My changes:** max_amount limit, currency normalisation, description updates
- **Verified by me:** 46 tests passing on Windows, Python 3.13.14
- **Understanding demonstrated:** input type checks; why a transaction ID stays fixed; frozen dataclasses; recording vs authorising expenses; yield pauses a function
- **Known limits:** two-decimal currencies only; no opening balance; nothing is persisted
- **To revisit:** scientific notation parsing; NaN raising InvalidOperation in comparisons
- **Decided:** feature modules (ADR 0003), repository interfaces (ADR 0004)
- **Next:** Day 6, services, CLI and logging