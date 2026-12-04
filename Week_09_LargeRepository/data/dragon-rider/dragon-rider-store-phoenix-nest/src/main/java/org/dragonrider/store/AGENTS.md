<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (main)

## Purpose
Phoenix Nest (Redis) implementations of the core persistence abstractions: features, properties and audit events.

## Contents
- `RelicVaultPhoenixNest.java` – feature store (extends `AbstractRelicVault`): `create/read/update/delete/readAll`, `enable/disable`, `exist`, role grants (`grantRoleOnFeature`, `removeRoleFromFeature`), group ops (`readGroup`, `enableGroup`, `addToGroup`, `readAllGroups`, ...). Constructors accept connection, host/port/password, or an XML features file to import.
- `PropertyStorePhoenixNest.java` – property store (extends `AbstractPropertyStore`): `createProperty`, `readProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `existProperty`, `clear`.
- `EventRepositoryPhoenixNest.java` – audit/usage events (extends `AbstractEventRepository`): `saveEvent`, `getEventByUUID`, hit-count queries (feature/host/user/source), `getFeatureUsageHistory`, `searchFeatureUsageEvents`, `getAuditTrail`, `purgeAuditTrail`, `purgeFeatureUsage`, `createSchema`; `UPPER_LIMIT` = 50000.
- `package-info.java` – package doc.

## Notes for agents
- All classes use `PhoenixNestConnection` and key prefixes from `PhoenixNestContants`.
- Each exposes `getJedis()`; callers are responsible for closing returned Jedis instances.
