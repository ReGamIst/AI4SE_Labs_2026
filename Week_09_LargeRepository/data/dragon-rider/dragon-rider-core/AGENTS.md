<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-core

## Purpose
Core Maven module (`jar`) of dragon-rider, a Java feature-toggle library: features, properties, toggle strategies, stores (in-memory, JDBC, key-value), caching, auditing and XML configuration.

## Contents
- `pom.xml` — module build; parent `dragon-rider-parent`; deps include spring-jdbc, jackson-databind; test deps junit, hsqldb, commons-dbcp, mockito-all.
- `.gitignore` — ignores `/target`.

## Subfolders
- `src/` — Maven source tree (`main`, `test`, `license`).

## Notes for agents
- Entry point is `org.dragonrider.DragonRider`. Class names are themed: `RelicVault` = feature store, `ToggleDoctrine` = strategy, `EstateScroll` = string property, `RelicLedger`/`EstateLedger`/`SettlementLedger` = JDBC feature/property/audit stores.
