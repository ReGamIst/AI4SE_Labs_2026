<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

Purpose: dragon-rider store implementations backed by Elasticsearch ("WyvernSpring") through Jest.

## Contents
- `RelicVaultWyvernSpring.java` - feature store (extends `AbstractRelicVault`): `create/read/readAll/update/delete/exist`, `enable/disable`, role grant/removal, group ops (`enableGroup`, `addToGroup`, `readAllGroups`...), `clear()`, `createSchema()`. Constructors: no-arg, `(connection)`, `(connection, xmlFile)`.
- `PropertyStoreWyvernSpring.java` - property store (extends `AbstractPropertyStore`): `existProperty`, `createProperty`, `readProperty`, `deleteProperty`, `readAllProperties`; constructor `(connection[, xmlFile])` imports properties from XML.
- `EventRepositoryWyvernSpring.java` - audit/event repository (extends `AbstractEventRepository`): `saveEvent`, `getEventByUUID`, hit counts (feature/host/user/source), `getFeatureUsageHistory`, `searchFeatureUsageEvents`, `getAuditTrail`, purge methods, `createSchema()`.

## Notes for agents
- All three delegate to `WyvernSpringConnection` (execute/search) and build requests with `WyvernSpringQueryBuilder`.
- Documents are stored under types `feature`, `property`, `event` (see `WyvernSpringConstants`).
