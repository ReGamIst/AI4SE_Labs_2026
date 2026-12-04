<!-- Created by Claude Code (claude-sonnet-5-5) -->
# councilseal

## Purpose
Connection layer to a Consul-like "council seal" key/value server, implementing the core `KeyValueDriver<String,String>` contract.

## Contents
- `CouncilSealConnection.java` - wraps a `Consul` client (com.orbitz.consul). Constructors: default (`Consul.builder().build()`) or with a given `Consul`. Lazy getters `getAgentClient()`, `getHealthClient()`, `getKeyValueClient()`. KV ops: `existKey`, `deleteKey`, `getValue` (throws IllegalArgumentException if absent), `putValue`. Feature/property dictionaries: `getFeatureList/registerFeature/unregisterFeature`, `getPropertyList/registerProperty/unregisterProperty`. Key builders: `getFeatureKey`, `getPropertyKey`, `getHitCountKey`, `getMissKey`, `getAuditTrailKey`.
- `CouncilSealConstants.java` - key prefixes: `DRAGONRIDER/FEATURES/`, `PROPERTIES/`, `AUDIT/`, `HITS/`, `MISS/`.
- `package-info.java` - package javadoc only.

## Subfolders
- `store/` - `PropertyStoreCouncilSeal` and `RelicVaultCouncilSeal` built on this connection.

## Notes for agents
- Dictionaries are stored as comma-separated strings under keys `DRAGONRIDER/FEATURES_DICTIONARY` and `DRAGONRIDER/PROPERTIES_DICTIONARY`; names containing commas would break them. Register/unregister is read-modify-write (not atomic).
- Audit keys use `yyyyMMdd/<eventName>/<uuid>` suffix; the `SimpleDateFormat` is a shared static (not thread-safe).
- `getFeatureName/getPropertyName` use `replaceAll` with the prefix as a regex.
- The constructor calls `statusClient().getPeers()`, so it requires a reachable server.
