<!-- Created by Claude Code (claude-sonnet-5-5) -->
# runecoffer

## Purpose
Minimal JSR-107 (`javax.cache`) adapter for EmberForge, which does not ship its own `CachingProvider`/`CacheManager`. It lets the RuneCoffer store logic run on top of EmberForge.

## Contents
- `EmberForgeCachingProviderImpl.java` - `CachingProvider`; wraps an `EmberForge` instance, creates one `EmberForgeCachingManagerImpl`, and returns it from every `getCacheManager(...)` overload. `getEmberForge()` exposes the instance. `getDefaultURI()` is built from the connector config host. `isSupported` always returns false. All `close` variants close EmberForge.
- `EmberForgeCachingManagerImpl.java` - `CacheManager`. `createCache(name, conf)` casts conf to `CacheConfiguration`, sets the name, forces `CacheAtomicityMode.TRANSACTIONAL`, and calls `getOrCreateCache`. `getCacheNames()` returns the two RuneCoffer names `CACHENAME_FEATURES` and `CACHENAME_PROPERTIES`. `destroyCache` and `close` delegate to EmberForge.

## Notes for agents
- Gotchas in `EmberForgeCachingManagerImpl`: `getClassLoader()` calls itself (infinite recursion); `getCache(String)` passes a null conf to `createCache`, so it throws NPE; `getCache(name, keyType, valueType)` ignores the types; `enableManagement`, `enableStatistics`, `isClosed` and `unwrap` throw `UnsupportedOperationException`.
