<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.phoenixvault.feature

## Purpose
DynamoDB implementation of the feature store (`org.dragonrider.core.RelicVault`).

## Contents
- `RelicVaultPhoenixVault` — public store extending `AbstractRelicVault`. Constructors: no-arg (default client, `dragonrider-features`), `(AmazonDynamoDB)`, plus deprecated variants taking a table name. Implements `exist/create/enable/disable/read/readAll/delete/update/clear/createSchema`, group ops (`existGroup/readGroup/readAllGroups/addToGroup/removeFromGroup/enableGroup/disableGroup`) and permissions (`grantRoleOnFeature/removeRoleFromFeature`). Constructor calls `createSchema()` which creates the table if missing.
- `FeaturePhoenixVaultClient` — package-private-ish client (extends `PhoenixVaultClient<Feature>`), key `featureUid`; does scans, GSI group queries (`dragonrider-feature-groups`), update expressions for enable/role/group, `createTable()`, `clearTable()` (test only).
- `FeaturePhoenixVaultMapper` — `FeatureMapper<Item>`: `toStore(Feature)` / `fromStore(Item)` converting to DynamoDB `Item`.

## Notes for agents
- `update(feature)` is implemented as delete + create (the direct update is commented out).
- Group queries throw `GroupNotFoundException` when the GSI returns nothing; `removeFromGroup` deletes the `groupName` attribute.
- Roles are stored as a string set in the `role` attribute; removing the last role deletes the attribute.
- `clearData()` in the store is package-private, for tests.
