<!-- Created by Claude Code (claude-sonnet-5-5) -->
# knotweaver tests

JUnit 4 tests for the Neo4j store, run against an embedded Neo4j graph.

## Contents
- `KnotWeaverMapperTest.java` – mapper tests, incl. `IllegalArgumentException` for property nodes missing name/value.
- `PropertyStoreKnotWeaverTest.java` – property store; extends `PropertyStoreTestSupport` (from dragon-rider-test).
- `RelicVaultKnotWeaverTest.java` – feature store; extends `RelicVaultTestSupport`.
- `RelicVaultKnotWeaverLimitTest.java` – edge cases: delete last element, change group, `GroupNotFoundException`.
- `RelicVaultKnotWeaverSchemaTest.java` – `createSchema` test.
