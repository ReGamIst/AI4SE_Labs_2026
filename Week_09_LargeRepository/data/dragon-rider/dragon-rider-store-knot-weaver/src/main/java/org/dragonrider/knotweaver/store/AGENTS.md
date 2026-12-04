<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store package

Neo4j-backed implementations of the DragonRider storage SPI (`org.dragonrider.knotweaver.store`).

## Contents
- `RelicVaultKnotWeaver.java` – feature store (extends `AbstractRelicVault`): `create/read/readAll/update/delete/exist`, `enable/disable`, `grantRoleOnFeature/removeRoleFromFeature`, group ops (`existGroup`, `readGroup`, `enableGroup`, `disableGroup`, `addToGroup`, `removeFromGroup`, `readAllGroups`), `clear`, `createSchema`. Constants `GROUPNAME`, `GROUP_NAME`.
- `PropertyStoreKnotWeaver.java` – property store (extends `AbstractPropertyStore`): `createProperty/readProperty/updateProperty/deleteProperty/existProperty/readAllProperties/listPropertyNames`, `clear`, `createSchema`.
- `package-info.java` – package docs.

## Notes for agents
- Both take a `GraphDatabaseService` via constructor or `setGraphDb`/`getGraphDb`; the no-arg constructors exist for container wiring.
- Cypher strings come from `DragonRiderKnotWeaverConstants` (QUERY_CYPHER_*); nodes are mapped to domain objects via `KnotWeaverMapper`.
