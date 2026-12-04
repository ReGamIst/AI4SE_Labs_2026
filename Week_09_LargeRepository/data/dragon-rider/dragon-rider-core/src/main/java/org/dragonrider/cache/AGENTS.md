<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache

## Purpose
Caching layer in front of the feature and property stores, with optional polling to refresh the cache.

## Contents
- `DRAGONRIDERCacheManager.java` — cache SPI: `putFeature/getFeature/evictFeature`, same for properties, `clearFeatures/clearProperties`, `listCached*Names`, `getCacheProviderName`.
- `InMemoryCacheManager.java` — default map-based implementation; `InMemoryCacheEntry.java` wraps cached values.
- `DragonRiderCacheProxy.java` — implements both `RelicVault` and `PropertyStore`, serving reads from the cache.
- `Store2CachePollingScheduler.java` / `Store2CachePollingWorker.java` — periodically reload cache from the underlying store.
- `package-info.java` — package doc.

## Subfolders
None.

## Notes for agents
- Enabled via `DragonRider.cache(DRAGONRIDERCacheManager)`; external cache providers implement the SPI.
