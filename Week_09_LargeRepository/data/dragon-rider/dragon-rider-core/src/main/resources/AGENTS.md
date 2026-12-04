<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/main/resources

## Purpose
Packaged resources: XML schemas for the configuration file and SQL DDL for JDBC stores.

## Contents
- `dragon-rider-1.2.0.xsd`, `-1.3.0.xsd`, `-1.4.0.xsd`, `-1.5.xsd`, `-1.6.xsd` — XSD versions for the features/properties XML (1.6 is newest).
- `schema-ddl.sql` — creates `DRAGONRIDER_FEATURES`, `DRAGONRIDER_ROLES`, `DRAGONRIDER_CUSTOM_PROPERTIES`, `DRAGONRIDER_PROPERTIES`, `DRAGONRIDER_AUDIT`.
- `schema-ddl-db2.sql` — DB2 variant using the `CONFIGURATION` schema (`FEATURES`, `PROPERTIES`, `CUSTOM_PROPERTIES`, `ROLES`, `AUDIT`).
- `schema-drop.sql` — drops the tables.

## Subfolders
None.

## Notes for agents
- Table/column names must match `store/JdbcStoreConstants.java`.
