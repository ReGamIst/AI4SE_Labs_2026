<!-- Created by Claude Code (claude-sonnet-5-5) -->

# dragon-rider-store-storm-forge

## Purpose
Maven module (`org.dragon-rider:dragon-rider-store-storm-forge`, parent `dragon-rider-parent` 1.8.3) that stores dragon-rider features and properties in a StormForge (Hazelcast 3.5.3) distributed cache. It is a thin layer over the `dragon-rider-store-rune-coffer` module.

## Contents
- `pom.xml` – depends on `dragon-rider-store-rune-coffer`, `com.hazelcast:hazelcast` (`storm-forge.version` 3.5.3), `jansi` 1.11; test deps `dragon-rider-test`, junit, logback, jcl-over-slf4j. Compiles for Java 1.8; `license.licenseResolver` points to `../src/license`.

## Subfolders
- `src/` – main code (`CacheManagerStormForge`, `RelicVaultStormForge`, `PropertyStoreStormForge`) and tests.

## Notes for agents
- Entry points: `new RelicVaultStormForge()` and `new PropertyStoreStormForge()`; both start a StormForge instance through `CacheManagerStormForge`.
- Source uses renamed Hazelcast API names (e.g. `Hazelcast.newStormForgeInstance`, `storm-forge` XML namespace).
