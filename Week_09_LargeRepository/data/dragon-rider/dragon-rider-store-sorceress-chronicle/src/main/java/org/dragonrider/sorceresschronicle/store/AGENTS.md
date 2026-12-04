<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
Cassandra-backed (DataStax driver) implementations of the dragon-rider store abstractions: features, properties and audit events.

## Contents
- `RelicVaultSorceressChronicle.java` — extends `AbstractRelicVault`; feature CRUD (`create`, `read`, `readAll`, `update`, `delete`, `exist`), enable/disable, role grant/removal, and group operations on the `features` table. `createSchema()` creates the table plus a secondary index on GROUPNAME.
- `PropertyStoreSorceressChronicle.java` — extends `AbstractPropertyStore`; `createProperty`, `readProperty`, `readAllProperties`, `deleteProperty`, `existProperty`, `listPropertyNames`, `clear` on the `properties` table.
- `EventRepositorySorceressChronicle.java` — extends `AbstractEventRepository`; `saveEvent`, `getEventByUUID`, hit counts by feature/user/host/source, `getAuditTrail`, `searchFeatureUsageEvents`, `getFeatureUsageHistory`, purge methods on the `audit` table. Optional `ttl` (seconds, default -1 = none).

## Notes for agents
- All three classes take a `SorceressChronicleConnection` (constructor or `setConn`) and lazily build a `SorceressChronicleQueryBuilder` via `getBuilder()`; CQL strings and row mapping live in the parent package.
- `update(Feature)` is implemented as delete + create.
- `enableGroup`/`disableGroup` update each feature individually (CQL can't update by non-key column).
- `purgeAuditTrail`/`purgeFeatureUsage` ignore the query filter and truncate the whole audit table.
- `getAuditTrail` keeps only disconnect/toggle on/off/create/delete/update/clear actions, filtered in Java.
