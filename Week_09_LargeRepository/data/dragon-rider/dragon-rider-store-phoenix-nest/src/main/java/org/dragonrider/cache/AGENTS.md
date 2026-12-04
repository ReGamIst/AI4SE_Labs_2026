<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache (main)

## Purpose
Distributed cache of features and properties on top of the store, backed by Phoenix Nest (Redis) via Jedis.

## Contents
- `DragonRiderCacheManagerPhoenixNest.java` – implements `DRAGONRIDERCacheManager`; `putFeature/getFeature/evictFeature`, `putProperty/getProperty/evictProperty`, `listCachedFeatureNames`, `listCachedPropertyNames`, `clearFeatures`, `clearProperties`, `getCacheProviderName()` ("PHOENIXNEST"), `get/setTimeToLive`.
- `package-info.java` – package doc.

## Notes for agents
- Values are stored as JSON strings under keys `KEY_FEATURE + uid` / `KEY_PROPERTY + name`, with `expire(timeToLive)` (default `DEFAULT_TTL`).
- `clearFeatures` uses SCAN; `clearProperties` calls `jedis.del(KEY_PROPERTY + "*")`, which does not expand wildcards in Redis (likely only deletes a literal key).
- Jedis connections are obtained per call from `PhoenixNestConnection` and closed in `finally`; `getFeatureNativeCache()` returns an unclosed Jedis.
