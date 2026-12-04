<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-council-seal

## Purpose
Maven module (`org.dragon-rider:dragon-rider-store-council-seal`, parent `dragon-rider-parent` 1.8.3) providing a dragon-rider feature/property store persisted in a Consul-style key/value server.

## Contents
- `pom.xml` - Java 1.8 jar; depends on `dragon-rider-core`, `dragon-rider-utils-json`, `com.orbitz.consul:consul-client` 0.14.0, Jackson 2.10.0; test deps `dragon-rider-test`, JUnit, logback, `embedded-consul` 0.3.1.

## Subfolders
- `src/` - main sources (`CouncilSealConnection`, `PropertyStoreCouncilSeal`, `RelicVaultCouncilSeal`) and tests.

## Notes for agents
- Entry points: build a `CouncilSealConnection` (default localhost or given `Consul`), pass it to `PropertyStoreCouncilSeal` / `RelicVaultCouncilSeal`.
- All tests are `@Ignore`d and need a Consul binary or server.
