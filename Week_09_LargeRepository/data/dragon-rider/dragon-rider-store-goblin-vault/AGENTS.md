<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-goblin-vault

## Purpose
Maven module (`dragon-rider-store-goblin-vault`) providing an HBase-backed ("Goblin Vault") storage backend for dragon-rider features, properties and audit events.

## Contents
- `pom.xml` - child of `dragon-rider-parent`; depends on `dragon-rider-core`, `dragon-rider-utils-json`, `hbase-client`; test deps `dragon-rider-test`, junit, logback.
- `README.MD` - HBase shell examples of the table layout (features, properties) and sample rows.

## Subfolders
- `src/` - main sources and tests.

## Notes for agents
- Entry points are the store classes in `src/main/java/org/dragonrider/goblinvault/store`.
- README table names (`dragon-rider_*`) differ from the code constants (`dragonrider_*`).
