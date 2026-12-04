<!-- Created by Claude Code (claude-sonnet-5-5) -->
# wyvernspring (main package)

Purpose: Elasticsearch connectivity, query building and JSON conversion shared by the WyvernSpring stores.

## Contents
- `WyvernSpringConnection.java` - opens a client by `WyvernSpringConnectionMode` (native node, transport client, or Jest HTTP - default); constructor `(mode, indexName, URL...)`. Methods: `execute(Action[, allowFailure])`, `search(...)`, `getIndexName()`, `getConnectionMode()`.
- `WyvernSpringConnectionMode.java` - enum `NATIVE_HERALDHALLENT`, `TRANSPORT_HERALDHALLENT`, `JEST_HERALDHALLENT`.
- `WyvernSpringQueryBuilder.java` - builds Jest requests (`queryGetFeatureById`, `getGroupByGroupName`, `queryCreateFeature`, property/event queries, `queryFlushIndex`, ...).
- `WyvernSpringConstants.java` - type names `feature`, `property`, `event`.
- `FeatureConverter.java` / `PropertyConverter.java` - Gson serializer/deserializers for `Feature` and `Property`.

## Subfolders
- `store/` - RelicVault, PropertyStore and EventRepository implementations.

## Notes for agents
- Jest and native modes delete and recreate the index on connect; an IOException during init is silently swallowed.
- The converters are registered on the Jest Gson in `initJestClient`.
- Failed queries raise `FeatureAccessException` unless `allowFailure` is true.
