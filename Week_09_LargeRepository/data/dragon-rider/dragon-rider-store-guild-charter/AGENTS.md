<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md — dragon-rider-store-guild-charter

## Purpose
Maven module (jar) that integrates dragon-rider property stores with Apache Commons Configuration. It lets a dragon-rider `PropertyStore` be used as a Commons `Configuration` and vice versa.

## Contents
- `pom.xml` — artifact `dragon-rider-store-guild-charter`; parent `org.dragon-rider:dragon-rider-parent:1.8.3`. Depends on `dragon-rider-core` (project version), `commons-configuration` (version property `guild-charter.version` = 1.10), and for tests `junit` and `dragon-rider-test`. Sets `license.licenseResolver` to `../src/license`.

## Subfolders
- `src/` — Maven source tree: `main` (the adapters `DragonCharter`, `PropertyStoreGuildCharter`) and `test`.

## Notes for agents
- All code is in the single package `org.dragonrider.commonsconf`.
- The `commons-configuration` dependency is the 1.x line (`org.apache.commons.configuration`).
