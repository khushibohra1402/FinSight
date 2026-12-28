# Progress

- **Position:** Phase 1, Week 1 complete
- **Built (AI-assisted):** project setup, amount validation, Transaction, Account, balance and expense totals, ADR 0001
- **My changes:** max_amount limit, currency normalisation, description updates
- **Verified by me:** 46 tests passing on Windows, Python 3.13.14
- **Understanding demonstrated:** input type checks; why a transaction ID stays fixed; frozen dataclasses; recording vs authorising expenses; yield pauses a function
- **Known limits:** two-decimal currencies only; no opening balance; nothing is persisted
- **To revisit:** scientific notation parsing; NaN raising InvalidOperation in comparisons
- **Open decision:** `domain/` vs `modules/` layout, settle by end of Week 2
- **Next:** Week 2, repositories, services and CLI