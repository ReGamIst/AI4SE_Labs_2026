<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-sorceress-chronicle

## Purpose
Maven module providing an Apache Cassandra storage backend for dragon-rider: feature store (`RelicVault`), property store and audit event repository, using the DataStax Java driver. ("Sorceress chronicle" is this repo's renamed Cassandra.)

## Contents
- `pom.xml` — artifact `dragon-rider-store-sorceress-chronicle`, parent `dragon-rider-parent` 1.8.3. Depends on `dragon-rider-core`, `dragon-rider-utils-json`, `cassandra-driver-core` 3.5.1; test deps `dragon-rider-test`, junit, logback, `cassandra-unit` 3.0.0.1.
- `.toDelete` — leftover marker file (not source).

## Subfolders
- `src/` — Maven `main` (Java code, DDL) and `test` (JUnit tests, fixtures) trees.

## Notes for agents
- Entry points: `SorceressChronicleConnection` plus `RelicVaultSorceressChronicle`, `PropertyStoreSorceressChronicle`, `EventRepositorySorceressChronicle` in `org.dragonrider.sorceresschronicle[.store]`; call `createSchema()` on each store to create tables.
- All tests in this module are `@Ignore`d.
