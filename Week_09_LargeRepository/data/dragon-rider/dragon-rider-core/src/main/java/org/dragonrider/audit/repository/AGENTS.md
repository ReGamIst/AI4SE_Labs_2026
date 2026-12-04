<!-- Created by Claude Code (claude-sonnet-5-5) -->
# audit/repository

## Purpose
Storage and querying of audit events (feature usage, audit trail, host/user/source statistics).

## Contents
- `EventRepository.java` — interface: `saveEvent`, `getEventByUUID`, `get*HitCount`, `get*PieChart`/`get*BarChart` (feature, host, user, source), `getFeatureUsageHistory`, `searchFeatureUsageEvents`, `getAuditTrail`, `purge*`, `createSchema`.
- `AbstractEventRepository.java` — shared base implementation.
- `InMemoryEventRepository.java` — in-memory implementation.
- `SettlementLedger.java` — JDBC implementation (table `DRAGONRIDER_AUDIT`).
- `package-info.java` — package doc.

## Subfolders
None.

## Notes for agents
- Another implementation, `KeyValueEventRepository`, lives in `store/kv`.
