<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
Feature store ("RelicVault") implementations: in-memory and JDBC.

## Contents
- `AbstractRelicVault.java` — shared base for `RelicVault`.
- `InMemoryRelicVault.java` — in-memory implementation.
- `RelicLedger.java` — JDBC implementation.
- `JdbcStoreConstants.java` — all SQL strings and column names; tables `DRAGONRIDER_FEATURES`, `DRAGONRIDER_ROLES`, `DRAGONRIDER_CUSTOM_PROPERTIES`, `DRAGONRIDER_PROPERTIES`, `DRAGONRIDER_AUDIT`.
- `JdbcQueryBuilder.java` — query building; `JdbcFeatureMapper.java`, `JdbcEventMapper.java` — row mappers.

## Subfolders
- `kv/` — key-value driver SPI and stores built on it.

## Notes for agents
- Schema DDL is in `src/main/resources/schema-ddl.sql`; keep it in sync with `JdbcStoreConstants`.
