<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-rune-coffer

**Purpose:** Maven module (jar, parent `dragon-rider-parent` 1.8.3) providing feature and property stores backed by any JSR-107 (JCache) provider.

## Contents
- `pom.xml` – depends on `dragon-rider-core` and `javax.cache:cache-api` 1.1.1; test deps: JSR-107 RI, EhCache 3.8.1, Hazelcast 3.12.4, `dragon-rider-test`, JUnit, logback. Compiles for Java 1.8.
- `.gitignore` – ignore rules.

## Subfolders
- `src/` – main code (`DragonRiderRuneCofferManager`, `RelicVaultRuneCoffer`, `PropertyStoreRuneCoffer`) and tests.

## Notes for agents
- The JCache provider is chosen by passing a `CachingProvider` class name to the store/manager constructors.
- Data is stored by value in caches `dragonriderFeatures` and `dragonriderProperties`.
