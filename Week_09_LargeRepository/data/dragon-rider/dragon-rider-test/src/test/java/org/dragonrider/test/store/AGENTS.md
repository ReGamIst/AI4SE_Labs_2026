<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (tests)

Concrete tests binding the abstract support bases to in-memory implementations, plus mocks.

## Contents
- `InMemoryRelicVaultTest.java` — extends `RelicVaultTestSupport`.
- `InMemoryPropertyStoreTest.java` — extends `PropertyStoreTestSupport`.
- `InMemoryEventStoreTest.java` — extends `EventRepositoryTestSupport`.
- `InMemoryFeatureCache.java` — extends `AbstractCacheManagerJUnitTest`.
- `AbstractCacheManagerTest.java` — additional cache manager tests.
- `MockRelicVault.java`, `MockPropertyStore.java` — mock implementations of `RelicVault` / `PropertyStore`.
