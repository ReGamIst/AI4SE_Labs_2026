<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-shaman-scroll-v3

## Purpose
Maven module providing a MongoDB storage backend (MongoDB Java driver 3.x) for dragon-rider: feature store, property store and event/audit repository.

## Contents
- `pom.xml` — module `dragon-rider-store-shaman-scroll-v3`, parent `dragon-rider-parent`; depends on `dragon-rider-core` and `mongo-java-driver`; test deps: `dragon-rider-test`, junit, logback, `fongo`, spring-test.
- `.gitignore` — git ignore rules.

## Subfolders
- `src/` — sources and tests (package `org.dragonrider.mongo`).

## Notes for agents
Main entry classes: `RelicVaultMongo`, `PropertyStoreMongo`, `EventRepositoryMongo` in `src/main/java/org/dragonrider/mongo/store`.
