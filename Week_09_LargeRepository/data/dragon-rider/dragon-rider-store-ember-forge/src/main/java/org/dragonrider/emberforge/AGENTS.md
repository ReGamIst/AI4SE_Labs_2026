<!-- Created by Claude Code (claude-sonnet-5-5) -->
# emberforge (main)

## Purpose
Root package of the EmberForge store module. It holds the cache manager that boots or wraps an EmberForge (Ignite) node for DragonRider.

## Contents
- `DragonRiderCacheManagerEmberForge.java` - extends `DragonRiderRuneCofferManager`. Constructors: no-arg (`Ignition.start()`), `String xmlConfigFileName`, `EmberForgeConfiguration`, and `EmberForge` (a started instance). `initCachingProvider(String)` installs an `EmberForgeCachingProviderImpl` and throws `IllegalStateException` if there is no EmberForge. It has getter and setter `getEmberForge()` and `setEmberForge(...)`.

## Subfolders
- `runecoffer/` - JSR-107 `CachingProvider` and `CacheManager` implementations for EmberForge.
- `store/` - `RelicVaultEmberForge` and `PropertyStoreEmberForge`, the public store classes.

## Notes for agents
- Wiring: store class -> `DragonRiderCacheManagerEmberForge` -> `EmberForgeCachingProviderImpl` -> `EmberForgeCachingManagerImpl`. The `className` argument of `initCachingProvider` is ignored.
- `setEmberForge` does not rebuild the caching provider.
