<!-- Created by Claude Code (claude-sonnet-5-5) -->

# stormforge/store (tests)

## Purpose
JUnit tests for the StormForge-backed feature and property stores.

## Contents
- `RelicVaultStormForgeTest.java` – extends `RelicVaultTestSupport`; creates a `RelicVaultStormForge` and imports features from `dragonrider.xml`.
- `PropertyStoreStormForgeTest.java` – extends `PropertyStoreTestSupport`; creates a `PropertyStoreStormForge` and imports properties from `dragonrider.xml`.

## Notes for agents
Test support base classes come from the `dragon-rider-test` module. Each test starts a real (embedded) cluster instance in `@BeforeClass`.
