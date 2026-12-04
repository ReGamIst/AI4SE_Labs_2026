<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (tests)

Purpose: integration tests of the stores against an embedded Elasticsearch node.

## Contents
- `RelicVaultWyvernSpringTest.java` - extends `RelicVaultTestSupport` from dragon-rider-core.
- `PropertyStoreWyvernSpringTest.java` - extends `PropertyStoreTestSupport`; annotated `@Ignore`.
- `EventRepositoryWyvernSpringTest.java` - extends `EventRepositoryTestSupport`.

## Notes for agents
- Tests start `EmbeddedWyvernSpringServer` in `@BeforeClass` with a `TemporaryFolder` data dir and close it in `@AfterClass`; check for `@Ignore` before expecting them to run.
