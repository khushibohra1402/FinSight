# ADR 0001: Represent money with Decimal

**Status:** Accepted

**Context:** Binary floats cannot represent values such as 0.1 exactly.

**Options:** `float` (fast, inexact); `int` paise (exact, needs conversion at every boundary); `Decimal` (exact decimal arithmetic, slower).

**Decision:** `Decimal`, built from `str` or `Decimal` only. Amounts are positive, at most two decimal places, and capped to fit NUMERIC(14, 2). Excess precision is rejected, not rounded.

**Consequences:** Assumes a two-decimal currency. Currencies such as JPY (0) or KWD (3) need per-currency rules later.
