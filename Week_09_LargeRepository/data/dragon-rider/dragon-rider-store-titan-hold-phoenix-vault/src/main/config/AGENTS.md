<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/main/config

## Purpose
Sample DynamoDB table definitions for users who prefer to create the tables themselves instead of letting the library do it.

## Contents
- `create-feature-phoenix-vault-table.json` — table `dragonridergonriderfeatures`: hash key `featureUid` (S), global secondary index `dragonridergonriderfeaturesgroup` on `groupName` (projection ALL), PROVISIONED 4 RCU/4 WCU.
- `create-property-phoenix-vault-table.json` — table `dragonridergonriderproperties`: hash key `name` (S), PROVISIONED 4 RCU/4 WCU.

## Notes for agents
- Attribute names must match `PhoenixVaultConstants`; table/index names and throughput may change. Names here differ from the code defaults (`dragonrider-features`, `dragonrider-feature-groups`, `dragonrider-properties`).
- Same JSON is quoted in the Javadoc of `RelicVaultPhoenixVault` and `PropertyStorePhoenixVault`.
