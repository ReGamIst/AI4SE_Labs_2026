<!-- Created by Claude Code (claude-sonnet-5-5) -->
# councilseal/store

## Purpose
Concrete dragon-rider stores backed by the Consul-style key/value connection (`CouncilSealConnection`).

## Contents
- `PropertyStoreCouncilSeal.java` - extends `KeyValuePropertyStore<String>`; constructor `(CouncilSealConnection)` uses `JsonStringPropertyMapper`. No-arg constructor just calls `super()`.
- `RelicVaultCouncilSeal.java` - extends `KeyValueRelicVault<String>` (feature store); constructor `(CouncilSealConnection)` uses `JsonStringFeatureMapper`. No-arg constructor just calls `super()`.
- `package-info.java` - package javadoc only.

## Subfolders
None.

## Notes for agents
- All logic lives in the core base classes; these classes only wire the connection and the JSON mappers (from `dragon-rider-utils-json`).
- Javadoc in the files still mentions JSR107/cache and is copy-pasted; the actual storage is the KV connection.
