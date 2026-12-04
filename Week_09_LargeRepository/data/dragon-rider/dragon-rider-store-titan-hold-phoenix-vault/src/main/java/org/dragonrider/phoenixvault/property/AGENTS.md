<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.phoenixvault.property

## Purpose
DynamoDB implementation of the property store (`org.dragonrider.property.store.PropertyStore`).

## Contents
- `PropertyStorePhoenixVault` — public store extending `AbstractPropertyStore`. Constructors: no-arg (default client, table `dragonrider-properties`), `(AmazonDynamoDB)`, plus deprecated table-name variants. Methods: `existProperty`, `createProperty`, `updateProperty(name, newValue)`, `readProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`, `createSchema`.
- `PropertyPhoenixVaultClient` — package-private client (extends `PhoenixVaultClient<Property<?>>`), key `name`; scans, `updateProperty` (sets `currentValue`), `getAllNames`, `createTable()`.
- `PropertyPhoenixVaultMapper` — `PropertyMapper<Item>`: `toStore(Property)` / `fromStore(Item)`.

## Notes for agents
- `updateProperty` first reads the property and calls `setValueFromString` to validate type compatibility before writing.
- `createProperty` throws `PropertyAlreadyExistException`; missing ones throw `PropertyNotFoundException`.
- Config keys: `dragonrider.store.phoenixvault.property.table.*`.
