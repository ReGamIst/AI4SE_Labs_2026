<!-- Created by Claude Code (claude-sonnet-5-5) -->
# mapper

## Purpose
Generic mapping contracts between Java objects and a store-specific representation.

## Contents
- `Mapper.java` — `Mapper<JAVA_OBJ, STORE_OBJ>` base interface.
- `FeatureMapper.java`, `PropertyMapper.java`, `EventMapper.java` — specializations for `Feature`, `Property<?>` and `Event`.
- `package-info.java` — package doc.

## Subfolders
None.

## Notes for agents
- JDBC stores provide implementations (`JdbcFeatureMapper`, `JdbcPropertyMapper`, `JdbcEventMapper`).
