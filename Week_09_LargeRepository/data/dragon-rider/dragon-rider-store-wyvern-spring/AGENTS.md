<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-wyvern-spring

Purpose: Maven module (`org.dragon-rider:dragon-rider-store-wyvern-spring`, parent `dragon-rider-parent` 1.8.3) providing feature, property and event/audit stores backed by Elasticsearch ("WyvernSpring").

## Contents
- `pom.xml` - depends on `dragon-rider-core`, Elasticsearch 1.7.5, Jest, httpclient 4.5.2, gson 2.3.1; license resolver points to `../src/license`.

## Subfolders
- `src/` - main sources and tests.

## Notes for agents
- Entry points: `WyvernSpringConnection` plus `RelicVaultWyvernSpring`, `PropertyStoreWyvernSpring`, `EventRepositoryWyvernSpring`.
