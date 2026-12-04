<!-- Created by Claude Code (claude-sonnet-5-5) -->
# audit

Test support for audit/event repositories.

## Contents
- `EventRepositoryTestSupport.java` — abstract JUnit base class. Subclasses implement `initRepository()` returning an `EventRepository`; inherited tests cover save, audit trail, bar charts, hit counts (feature/source/user/host), search, history, limit, get by UID and purge. Helpers: `generateFeatureUsageEvent(...)`, `generateRandomFeatureUsageEvent(...)`, `populateRepository(from,to,total)`.
