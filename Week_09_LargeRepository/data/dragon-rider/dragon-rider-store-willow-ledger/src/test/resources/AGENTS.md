<!-- Created by Claude Code (claude-sonnet-5-5) -->
# resources

## Purpose
Spring context and SQL scripts used by the WillowLedger tests.

## Contents
- `applicationContext-jdbc-test.xml` - Spring beans (datasource, stores) for the JDBC tests.
- `ff-store.sql` / `schemanamed-ff-store.sql` - default and schema-qualified DDL for the store tables.
- `ddl-prefix-schema.sql` - DDL with prefixed table names: `T_DRAGONRIDER_FEATURES_01`, `T_DRAGONRIDER_ROLES_01`, `T_DRAGONRIDER_CUSTOM_PROPERTIES_01`, `T_DRAGONRIDER_PROPERTIES_01`, `T_DRAGONRIDER_AUDIT_01`.
- `ddl-prefix-data.sql` - sample data for the prefixed schema.
