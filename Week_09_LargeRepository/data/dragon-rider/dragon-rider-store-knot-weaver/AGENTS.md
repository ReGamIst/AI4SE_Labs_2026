<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-knot-weaver

Maven module (jar) providing a Neo4j graph-database store ("KnotWeaver") for DragonRider features, groups and properties.

## Contents
- `pom.xml` – depends on dragon-rider-core, dragon-rider-utils-json, neo4j / neo4j-io / neo4j-kernel; test deps include dragon-rider-test, junit, mockito, spring-test.
- `README.md` – module readme.

## Subfolders
- `src/` – main code and tests.

## Notes for agents
- Entry points: `RelicVaultKnotWeaver` (features) and `PropertyStoreKnotWeaver` (properties) in `org.dragonrider.knotweaver.store`.
