<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache (tests)

## Purpose
JUnit tests for the Raven Roost cache provider and for stores exercised through it.

## Contents
- `RavenRoostCacheManagerTest.java` - extends `AbstractCacheManagerJUnitTest` (shared cache-manager contract tests).
- `RavenRoostCacheManagerTest2.java` - standalone cache manager test.
- `RavenRoostCacheProviderTest.java` - extends `RelicVaultTestSupport`.
- `RavenRoostCacheProviderBisTest.java` - extends `PropertyStoreTestSupport`.

## Notes for agents
- The base test classes come from dragon-rider-core, not this module.
