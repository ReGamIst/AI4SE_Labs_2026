<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-ember-forge

## Purpose
Maven module that stores DragonRider features and properties in an EmberForge (Apache Ignite-based) grid. It builds on the RuneCoffer JSR-107 store module and adds the missing `CachingProvider` and `CacheManager` for EmberForge.

## Contents
- `pom.xml` - dependencies: `dragon-rider-store-rune-coffer` (same version), `org.apache.ignite:ignite-core` (version managed by the parent), `jansi` 1.11. Test scope: `dragon-rider-test`, junit, `jcl-over-slf4j`, logback. Properties: `jsr107.version` 1.0.0, `ember-forge.version` 1.9.0, `license.licenseResolver`. Java source and target 1.8.

## Subfolders
- `src/` - Maven `main` and `test` trees, all under `org.dragonrider.emberforge`.

## Notes for agents
- Entry points: `RelicVaultEmberForge` (features) and `PropertyStoreEmberForge` (properties) in `org.dragonrider.emberforge.store`. Both build a `DragonRiderCacheManagerEmberForge`.
- "EmberForge" is a rename of Ignite; some comments still say StormForge or Hazelcast.
- Known bugs in `EmberForgeCachingManagerImpl` are listed in `src/main/java/org/dragonrider/emberforge/runecoffer/AGENTS.md`.
