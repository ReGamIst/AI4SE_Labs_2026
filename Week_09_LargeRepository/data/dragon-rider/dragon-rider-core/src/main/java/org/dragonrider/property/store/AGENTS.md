<!-- Created by Claude Code (claude-sonnet-5-5) -->
# property/store

## Purpose
Persistence of properties (typed configuration values).

## Contents
- `PropertyStore.java` — interface: `existProperty`, `createProperty`, `readProperty`, `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `importProperties`, `clear`, `createSchema`.
- `AbstractPropertyStore.java` — shared base; `InMemoryPropertyStore.java` — in-memory.
- `EstateLedger.java` — JDBC implementation (table `DRAGONRIDER_PROPERTIES`); `JdbcPropertyMapper.java` — row mapping.
- `package-info.java` — package doc.

## Subfolders
None.
