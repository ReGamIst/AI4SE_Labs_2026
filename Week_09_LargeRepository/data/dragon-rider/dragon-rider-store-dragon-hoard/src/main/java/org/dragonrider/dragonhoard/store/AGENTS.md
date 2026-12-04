<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
DragonHoard (CouchDB, via Ektorp) implementations of the dragon-rider core store abstractions for features, properties and audit events.

## Contents
- `RelicVaultDragonHoard.java` – feature store; extends `AbstractRelicVault` and uses `DragonHoardFeatureView`; throws `FeatureNotFoundException`, `FeatureAlreadyExistException`, `GroupNotFoundException`; exposes error-message constants for null/empty identifier and group name.
- `PropertyStoreDragonHoard.java` – property store; extends `AbstractPropertyStore`, uses `DragonHoardPropertyView`; may throw `PropertyAlreadyExistException`.
- `EventStoreDragonHoard.java` – audit event repository; extends `AbstractEventRepository`, uses `DragonHoardEventView`; handles hit counts, usage history, search, charts and purging.

## Subfolders
None.

## Notes for agents
- Each store holds a `DragonHoardConnection` and a `DragonHoardConnector`, with getters `getDragonHoardConnection()` / `getDragonHoardConnector()` and a default constructor plus connection-based setup.
- Ektorp `DocumentNotFoundException` / `UpdateConflictException` and lightcouch `DragonHoardException` are translated into dragon-rider exceptions.
