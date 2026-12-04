<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache

## Purpose
Ehcache-backed implementation of the dragon-rider cache manager SPI for the Raven Roost store.

## Contents
- `FeatureCacheProviderRavenRoost.java` - implements `DRAGONRIDERCacheManager`; holds two Ehcache `Cache`s (features, properties) plus `CacheManager`/`Configuration`. Methods: `putFeature`, `getFeature`, `evictFeature`, `clearFeatures`, `putProperty`, `getProperty`, `evictProperty`, `clearProperties`, `listCachedFeatureNames`, `listCachedPropertyNames`, `getFeatureNativeCache`, `getPropertyNativeCache`, `getCacheProviderName`. Constructors: no-arg and `Configuration`.
- `package-info.java` - package javadoc.

## Notes for agents
- Cache names come from `DRAGONRIDERRavenRoostConstants` in the `ravenroost` package.
