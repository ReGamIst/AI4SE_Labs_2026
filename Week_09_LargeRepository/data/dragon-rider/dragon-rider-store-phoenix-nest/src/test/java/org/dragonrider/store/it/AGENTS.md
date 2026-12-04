<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store/it (test)

## Purpose
Integration tests of the Phoenix Nest stores.

## Contents
- `RelicVaultPhoenixNestTestIT.java` – extends `RelicVaultTestSupport` (feature store).
- `PropertyStorePhoenixNestTestIT.java` – extends `PropertyStoreTestSupport`.
- `EventRepositoryTestIT.java` – tests `EventRepositoryPhoenixNest`.

## Notes for agents
`*TestIT` classes run via maven-failsafe against a Phoenix Nest started by the pom.
