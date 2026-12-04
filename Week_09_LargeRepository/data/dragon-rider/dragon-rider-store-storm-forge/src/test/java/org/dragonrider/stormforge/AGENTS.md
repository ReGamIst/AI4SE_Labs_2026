<!-- Created by Claude Code (claude-sonnet-5-5) -->

# stormforge (tests)

## Purpose
Test package for the StormForge cache manager, plus the store tests in a subfolder.

## Contents
- `CacheManagerStormForgeTest.java` – extends `AbstractCacheManagerJUnitTest`; builds a default `CacheManagerStormForge` in `@BeforeClass` and returns it from `getCacheManager()`.

## Subfolders
- `store/` – tests for `RelicVaultStormForge` and `PropertyStoreStormForge`.
