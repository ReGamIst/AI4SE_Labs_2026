<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.phoenixvault

## Purpose
Shared base code for the DynamoDB-backed stores: a generic client and the constants for config keys and attribute/table names.

## Contents
- `PhoenixVaultClient<T>` — abstract base wrapping `AmazonDynamoDB`/`DynamoDB` `Table`. Public: `getItem(id)` (throws via `notFoundException`), `deleteItem(id)`, `tableExists()`, `deleteTable()`. Abstract: `createTable`, `notFoundException`, `get`, `put`, `getAll`, `loadProperties`. Fields `tableName`, `key`, `billingMode`, `billingRCU/WCU`.
- `PhoenixVaultConstants` — interface: config file name `dragonrider-phoenixvault.properties`; keys `dragonrider.store.phoenixvault.{feature|property}.table.{name|billing|billing.rcu|billing.wcu}`; defaults RCU/WCU 5; table names `dragonrider-properties`, `dragonrider-features`; GSI `dragonrider-feature-groups`; attribute names (`featureUid`, `groupName`, `enable`, `description`, `strategy`, `role`, `properties`; `name`, `currentValue`, `fixedValues`, `type`).

## Subfolders
- `feature/` — feature store (`RelicVault`) implementation, client and mapper.
- `property/` — property store implementation, client and mapper.

## Notes for agents
- The constructor loads the classpath properties file (if present) via `loadPropertiesIfExist()`, which overrides the table name passed to the (deprecated) constructor.
- Config file name/key prefix is `dragonrider...` (no hyphens), whereas the test resource file is named `dragon-rider-phoenix-vault.properties` — they do not match.
