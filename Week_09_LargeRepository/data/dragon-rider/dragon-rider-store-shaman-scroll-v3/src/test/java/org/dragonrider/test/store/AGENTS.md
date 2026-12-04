<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (tests)

## Purpose
Tests for the Mongo store classes, run against an embedded fake Mongo (fongo).

## Contents
- `DBObjectBuilderTest` — tests the document builders and `MongoEventMapper`.
- `PropertyStoreMongoCollectionCore1Test` — extends `PropertyStoreTestSupport` (from dragon-rider-test); tests `PropertyStoreMongo`.
- `RelicVaultMongoCollectionCore1Test` — extends `RelicVaultTestSupport`; tests `RelicVaultMongo` (plus an empty-list attributes case).

## Notes for agents
Shared test suites come from the `dragon-rider-test` dependency; these classes mainly supply the Mongo-backed store.
