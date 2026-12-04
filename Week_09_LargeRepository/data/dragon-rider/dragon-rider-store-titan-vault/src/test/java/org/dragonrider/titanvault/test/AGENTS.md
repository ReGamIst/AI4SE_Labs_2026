<!-- Created by Claude Code (claude-sonnet-5-5) -->

# test

## Purpose
Integration-style tests for the TitanVault stores.

## Contents
- `RelicVaultTitanVaultTest.java` - extends `RelicVaultTestSupport`; builds a connection to 127.0.0.1 (Administrator/password), clears the store and imports `dragonrider.xml`.
- `PropertyStoreTitanVaultTest.java` - extends `PropertyStoreTestSupport`; same setup, imports `test-dragonrider-features.xml`.

## Notes for agents
- Both classes are `@Ignore`d because they need a live TitanVault/Couchbase server with the buckets pre-created.
- Support base classes come from the `dragon-rider-test` dependency.
