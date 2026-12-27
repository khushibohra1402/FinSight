# Question bank: Day 1

## Foundational: Why not use float for money?
**Answer:** floats are binary fractions, so many decimal values are only approximated and errors show up in sums and comparisons.
**Deeper:** 0.1 has no finite base-2 expansion, just as 1/3 has none in base 10.
**Follow-up:** Is Decimal exact for 1/3? (No. It rounds to the context precision, 28 digits by default.)
**Common mistake:** saying round() fixes it, or building `Decimal(0.1)` from a float.

## Intermediate: Decimal or integer paise?
**Answer:** both are exact. Integers are fast and compact; Decimal keeps the unit readable and maps to PostgreSQL NUMERIC.
**Deeper:** integer minor units need the currency's exponent to be interpreted.
**Follow-up:** How would you split 100.00 three ways? (Allocate the leftover paisa explicitly.)
**Common mistake:** claiming one is always right.

## Advanced: Why reject 10.999 instead of rounding?
**Answer:** silent rounding changes the user's data. Rounding belongs in calculations where the business defines the rule.
**Follow-up:** ROUND_HALF_UP vs ROUND_HALF_EVEN?
**Common mistake:** assuming Python's default is half-up (Decimal defaults to half-even).

## Project-specific: Why keep this in a domain package?
**Answer:** the rule then applies to the CLI today and the API or CSV import later, and is testable without them.
**Follow-up:** Won't Pydantic duplicate it? (The schema can call the domain function.)
**Common mistake:** validating only in the API route.

## Scenario: What breaks with one million users?
**Answer:** not this function, which holds no state. Pressure would come from storage, aggregation queries and concurrent writes.
**Follow-up:** Where would you add an index?
**Common mistake:** proposing microservices before measuring.
