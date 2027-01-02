# ADR 0003: Organise code by feature

**Status:** Accepted

**Context:** The roadmap showed both `domain/` and `modules/<feature>/` layouts.

**Decision:** `modules/<feature>/` for business code, `core/` for shared rules. Each feature's `domain.py` stays free of frameworks and I/O.

**Consequences:** Related code sits together. Dependencies between features need care to avoid cycles.
