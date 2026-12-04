<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md – src/test/resources

## Purpose
Test classpath resources: feature definitions, Spring context and logging config.

## Contents
- `test-dragon-rider-security-spring.xml` – dragon-rider `<features>` file: feature `first` (enabled, role `ROLE_USER`) and `third` (enabled, roles `X`, `Y`).
- `applicationContext-dragon-rider-security.xml` – Spring beans file defining a `dragon-rider` bean with an in-memory store and `SpringSecurityAuthorisationManager` as `authorizationsManager`.
- `logback.xml` – console appender, root level WARN, `org.springframework` WARN.

## Notes for agents
- The Spring XML uses class names with hyphens (`org.dragon-rider.DragonRider`, `org.dragon-rider.store.InMemoryRelicVault`), which are not valid Java package names; this looks like a rename artifact and would not resolve.
- File names differ from those referenced in the tests (see the test folder's AGENTS.md).
