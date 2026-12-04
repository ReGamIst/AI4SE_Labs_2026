<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
Goblin Vault (HBase-client based) implementations of the dragon-rider core store abstractions: features, properties and audit events.

## Contents
- `RelicVaultGoblinVault.java` - extends `AbstractRelicVault` (feature store): `createSchema`, `exist`, `create`, `enable`, `disable`, `read`, `readAll`, `update`, `delete`, `clear`, `getConn`/`setConn`.
- `PropertyStoreGoblinVault.java` - extends `AbstractPropertyStore`: `createSchema`, `existProperty`, `createProperty`, `readProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`.
- `EventRepositoryGoblinVault.java` - extends `AbstractEventRepository`: `saveEvent`, `getEventByUUID`, hit-count queries (feature/host/user/source), `getFeatureUsageHistory`, `searchFeatureUsageEvents`, `getAuditTrail`, `purgeFeatureUsage`, `purgeAuditTrail`.

## Subfolders
None.

## Notes for agents
- Each class has a no-arg constructor (creates its own `GoblinVaultConnection`) and a constructor taking a `GoblinVaultConnection`.
- Row/column conversion is delegated to the classes in `../mapper`; table and column names come from `GoblinVaultConstants`.
