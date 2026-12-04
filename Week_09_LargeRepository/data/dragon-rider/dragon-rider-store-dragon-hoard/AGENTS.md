<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-dragon-hoard

## Purpose
Maven module (jar) providing a CouchDB-backed ("DragonHoard") persistence store for dragon-rider features, properties and audit events, built on Ektorp/LightCouch.

## Contents
- `pom.xml` – child of `dragon-rider-parent`. Dependencies: `dragon-rider-core`, `dragon-rider-utils-json`, `lightcouch`, `org.ektorp`, `org.ektorp.spring`, `lombok`, `commons-codec`; test: `dragon-rider-test`, spring-test, junit, mockito-all, logback, testcontainers.

## Subfolders
- `src/` – Maven sources: `main` (connection, views, documents, stores) and `test` (store tests, fixture XML).

## Notes for agents
- Entry points: `RelicVaultDragonHoard` (features), `PropertyStoreDragonHoard`, `EventStoreDragonHoard`, all configured through `DragonHoardConnection`.
- Defaults: database `dragonrider`, port 5984, doc types `dragonrider_feature|property|event`.
