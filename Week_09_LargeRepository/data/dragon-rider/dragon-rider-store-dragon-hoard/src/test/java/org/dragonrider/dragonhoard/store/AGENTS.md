<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (tests)

## Purpose
Tests for the DragonHoard store implementations.

## Contents
- `EventStoreDragonHoardTest.java` – tests for host/user/source/feature hit counts, usage history, event search, saving events and audit trail, bar charts and purging.
- `PropertyStoreDragonHoardTest.java` – tests for `PropertyStoreDragonHoard`.
- `RelicVaultDragonHoardTest.java` – tests for `RelicVaultDragonHoard`.

## Subfolders
None.

## Notes for agents
- The pom includes `testcontainers`, `dragon-rider-test`, spring-test, junit and mockito, so tests likely rely on a CouchDB instance/container and shared base test suites.
