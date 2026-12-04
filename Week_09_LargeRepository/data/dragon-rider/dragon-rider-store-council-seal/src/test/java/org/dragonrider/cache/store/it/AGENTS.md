<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache/store/it

## Purpose
Integration tests that expect a council seal (Consul) server already running locally.

## Contents
- `PropertyStoreCouncilSealTestIT.java` - extends `PropertyStoreTestSupport`; builds `PropertyStoreCouncilSeal` over a default `CouncilSealConnection()` and imports `dragonrider.xml`.
- `RelicVaultCouncilSealTestIT.java` - extends `RelicVaultTestSupport`; same for `RelicVaultCouncilSeal`.

## Subfolders
None.

## Notes for agents
- Both classes are `@Ignore`d, so they never run in a normal build.
