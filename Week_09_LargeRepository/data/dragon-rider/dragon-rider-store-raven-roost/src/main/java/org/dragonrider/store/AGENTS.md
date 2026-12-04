<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
Store implementations that keep features, properties and events in Ehcache (optionally Terracotta-clustered via XML config).

## Contents
- `RelicVaultRavenRoost.java` - extends `AbstractRelicVault` (feature store): `create`, `read`, `readAll`, `update`, `delete`, `exist`, `enable`/`disable`, role grants (`grantRoleOnFeature`, `removeRoleFromFeature`), group ops (`readGroup`, `enableGroup`, `addToGroup`, ...), `clear`. Constructors: no-arg, `Configuration`, XML string.
- `PropertyStoreRavenRoost.java` - extends `AbstractPropertyStore`: `createProperty`, `readProperty`, `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `existProperty`, `clear`. Same three constructors.
- `EventRepositoryRavenRoost.java` - extends `AbstractEventRepository`; implements `saveEvent`, hit-count queries, audit trail, purge and `createSchema` methods for this backend.
- `package-info.java` - package javadoc.

## Notes for agents
- The stores take the same three constructor forms as `DragonRiderRavenRoostWrapper`, which provides their caches.
