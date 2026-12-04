<!-- Created by Claude Code (claude-sonnet-5-5) -->

# store

## Purpose
DragonRider store implementations backed by TitanVault buckets (Couchbase Java client, N1QL queries).

## Contents
- `RelicVaultTitanVault.java` - extends `AbstractRelicVault`; feature CRUD, enable/disable, role grants, group operations, `clear()` (bucket flush). `readAll()` uses `SELECT * FROM <featureBucket>`; group methods filter `readAll()` in memory.
- `PropertyStoreTitanVault.java` - extends `AbstractPropertyStore`; property CRUD, `readAllProperties()` via N1QL, `clear()`. `createProperty` rejects values not in `fixedValues`.
- `EventRepositoryTitanVault.java` - stub that only runs a `ViewQuery` (`queryView(bucket, design, view)`) and prints rows; no real audit repository.

## Notes for agents
- Both stores take a `TitanVaultConnection` (constructor or `setTitanVaultConnection`) and lazily fetch their bucket.
- `createSchema()` throws `UnsupportedOperationException`; buckets and primary indexes must be created manually (see root README).
- Documents are keyed by feature uid / property name.
