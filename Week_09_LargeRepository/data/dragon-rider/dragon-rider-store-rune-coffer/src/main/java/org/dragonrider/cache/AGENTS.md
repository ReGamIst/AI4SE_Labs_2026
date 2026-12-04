<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache package

**Purpose:** Adapter between dragon-rider's `DRAGONRIDERCacheManager` (from core) and a JSR-107 `CacheManager`.

## Contents
- `DragonRiderRuneCofferManager.java` – implements `DRAGONRIDERCacheManager`; holds a features cache (`dragonriderFeatures`, `CACHENAME_FEATURES`) and a properties cache (`dragonriderProperties`, `CACHENAME_PROPERTIES`), both `Cache<String, ...>`, store-by-value, statistics off. Methods: putFeature/getFeature/evictFeature, putProperty/getProperty/evictProperty, clearFeatures/clearProperties, listCachedFeatureNames/listCachedPropertyNames, getFeaturesCache/getPropertiesCache.
- `package-info.java` – package declaration only.

## Notes for agents
- Constructors: no-arg (no provider; `getCachingProvider()` throws `IllegalStateException` until `setCachingProvider` is called), `(CachingProvider)`, and `(String providerClassName)`. The String form uses `Caching.getCachingProvider(name)` (default provider if null) and yields a null provider on RuntimeException.
- Override `getFeatureCacheConfiguration()`, `getPropertyCacheConfiguration()` or `initCachingProvider()` to customise.
- Features are keyed by `getUid()`, properties by `getName()`.
