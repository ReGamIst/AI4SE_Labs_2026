<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.sorceresschronicle (tests)

## Purpose
JUnit tests for the Cassandra store classes.

## Contents
- `SorceressChronicleTest.java` — tests for constants/mapper private constructors, query builder, connection setup; uses an embedded Cassandra (cassandra-unit) started on port 9142 in `@BeforeClass`.
- `RelicVaultSorceressChronicleTest.java` — extends `RelicVaultTestSupport` (from the dragon-rider-test module).
- `PropertyStoreSorceressChronicleTest.java` — extends `PropertyStoreTestSupport`.
- `EventRepositorySorceressChronicleTest.java` — extends `EventRepositoryTestSupport`.

## Notes for agents
- All four test classes are annotated `@Ignore` (the embedded Cassandra is noted as not working), so none currently run.
