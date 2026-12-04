<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/test/java/org/dragonrider/emberledger

## Purpose
JUnit 4 tests for the Archaius ("ember ledger") bridge classes.

## Contents
- `PropertyStoreAsEmberLedgerInputTest` - polls an `InMemoryPropertyStore` through `DragonRiderPolledConfigurationSource` into a `DynamicConfiguration` (`FixedDelayPollingScheduler`); also covers the no-store case.
- `PropertyStoreEmberLedgerCommonsConfTest` - extends `PropertyStoreTestSupport`; wraps a `DragonCharter` in `PropertyStoreEmberLedger`; tests creating/updating `PropertyLogLevel`.
- `PropertyStoreEmberLedgerPolledSourceTest` - extends `PropertyStoreTestSupport`; builds `PropertyStoreEmberLedger` from a polled `DynamicConfiguration`.

## Notes for agents
- Some tests use `@Test(expected = IllegalStateException.class)` (polling without a store, or an unconfigured `PropertyStoreGuildCharter`).
- Fixtures are in `src/test/resources`.
