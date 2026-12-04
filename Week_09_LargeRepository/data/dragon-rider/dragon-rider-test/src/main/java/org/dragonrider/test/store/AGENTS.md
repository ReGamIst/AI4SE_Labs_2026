<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

Test support for feature stores.

## Contents
- `RelicVaultTestSupport.java` — abstract JUnit base; subclasses implement `initStore()` returning a `RelicVault` (and may override `enablePause()`). Contract tests for read, enable/disable, create/add, etc. Default reference store is `new InMemoryRelicVault(TEST_FEATURES_FILE)`; uses `AssertDragonRider`.
- `package-info.java` — package docs.
