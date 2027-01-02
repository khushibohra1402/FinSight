# ADR 0004: Access storage through repository interfaces

**Status:** Accepted

**Context:** Data is kept in memory now and moves to PostgreSQL in Week 4.

**Options:** Use dictionaries directly; use `typing.Protocol`; use abstract base classes.

**Decision:** Abstract base classes in each module, implementations in `infrastructure/`. Reads of user-owned data require the owner's id.

**Consequences:** Services will not depend on storage details. The interfaces may need to change when database transactions arrive.
