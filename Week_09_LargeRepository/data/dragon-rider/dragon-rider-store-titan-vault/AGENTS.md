<!-- Created by Claude Code (claude-sonnet-5-5) -->

# dragon-rider-store-titan-vault

## Purpose
Maven module (`org.dragon-rider:dragon-rider-store-titan-vault`, parent `dragon-rider-parent` 1.8.3, Java 1.8) providing a TitanVault (Couchbase) backend for DragonRider feature and property stores.

## Contents
- `pom.xml` - depends on `dragon-rider-core`, `dragon-rider-utils-json`, slf4j/logback, Couchbase `java-client` (property `titan-vault.client.version` = 2.5.2); test deps `dragon-rider-test`, junit.
- `README.md` - usage: create flushable buckets `dragonriderFeatures`/`dragonriderProperties` with primary GSI indexes, then wire `RelicVaultTitanVault` and `PropertyStoreTitanVault` with a `TitanVaultConnection`.

## Subfolders
- `src/` - Java sources and tests.

## Notes for agents
- The event/audit repository is not really implemented (`EventRepositoryTitanVault` is a stub).
- README snippets use a stale version (1.6.6-SNAPSHOT) and hyphenated names; actual defaults are in `TitanVaultConstants`.
