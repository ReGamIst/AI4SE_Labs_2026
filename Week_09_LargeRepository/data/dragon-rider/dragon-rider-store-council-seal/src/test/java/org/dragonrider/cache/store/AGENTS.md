<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache/store

## Purpose
Tests of the council seal stores against an embedded server started in the test.

## Contents
- `PropertyStoreCouncilSealEmbeddedTest.java` - extends `PropertyStoreTestSupport` (from `dragon-rider-test`); starts embedded Consul (`com.pszymczyk.consul`) with a custom config (datacenter `test-dc`, HTTP port 8800) in `@BeforeClass`, closes it in `@AfterClass`; `initPropertyStore()` returns a `PropertyStoreCouncilSeal`.
- `RelicVaultCouncilSealEmbeddedTest.java` - same for `RelicVaultCouncilSeal` via `initStore()`, extending the relic vault test support.

## Subfolders
- `it/` - integration tests needing an external server.

## Notes for agents
- Both classes are `@Ignore`d (at least the property one; they import `dragonrider.xml`, which does not match the resource file name `dragon-rider.xml`).
