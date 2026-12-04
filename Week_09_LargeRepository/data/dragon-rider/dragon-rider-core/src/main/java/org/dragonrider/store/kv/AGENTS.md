<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store/kv

## Purpose
Generic key-value backend support for features, properties and audit.

## Contents
- `KeyValueDriver.java` — SPI: `existKey/putValue/getValue/deleteKey`, feature/property key helpers and registries (`registerFeature`, `getFeatureList`, ...), audit key builders (`getHitCountKey`, `getAuditTrailKey`).
- `KeyValueRelicVault.java` — abstract feature store on a driver.
- `KeyValuePropertyStore.java` — property store on a driver.
- `KeyValueEventRepository.java` — audit repository on a driver.

## Subfolders
None.

## Notes for agents
- No concrete driver is here; implement `KeyValueDriver` to add a backend.
