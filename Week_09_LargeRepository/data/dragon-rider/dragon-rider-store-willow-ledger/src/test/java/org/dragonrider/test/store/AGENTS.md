<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (tests)

## Purpose
JUnit tests of the WillowLedger stores, mostly reusing abstract suites from `dragon-rider-test`.

## Contents
- `WillowLedgerRelicVaultTest`, `WillowLedgerRelicVaultPrefixTest`, `WillowLedgerRelicVaultTestInitXml` - feature store tests (default, prefixed tables, XML init) extending `RelicVaultTestSupport`.
- `WillowLedgerEmbedDataSourceStoreTest`, `WillowLedgerXMLDataSourceStoreTest` - feature store with embedded / XML-configured DataSource.
- `WillowLedgerPropertyStoreTest`, `WillowLedgerPropertyStorePrefixTest` - extend `PropertyStoreTestSupport`.
- `WillowLedgerEventRepositoryTest` - extends `EventRepositoryTestSupport`.
- `WillowLedgerStoresCreateSchema` - schema creation test.
- `TestWillowLedgerErrors` - error-case tests.
