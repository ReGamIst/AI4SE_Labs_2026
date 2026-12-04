<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-test

Maven module (`dragon-rider-test`, child of `dragon-rider-parent`) providing reusable test utilities for dragon-rider, a Java feature-toggle library. Other modules depend on it to run shared contract tests against their own store implementations.

## Contents
- `pom.xml` — depends on `dragon-rider-core`, plus slf4j/logback, junit, hsqldb, mockito-all, spring-jdbc.
- `.gitignore` — ignore rules.

## Subfolders
- `src/` — main (toolkit) and test sources.

## Notes for agents
- To test a new `RelicVault`, `PropertyStore`, `EventRepository` or cache manager, extend the matching abstract class (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`) and implement its `init*`/`get*` factory method.
