<!-- Created by Claude Code (claude-sonnet-5-5) -->
# ravenroost

## Purpose
Low-level Ehcache setup shared by the Raven Roost stores and cache provider.

## Contents
- `DragonRiderRavenRoostWrapper.java` - final class creating the Ehcache `CacheManager` and the two caches; constructors take nothing, an Ehcache `Configuration`, or an XML config string/path. Accessors `getCacheFeatures()` and `getCacheProperties()`.
- `DRAGONRIDERRavenRoostConstants.java` - constants: `DEFAULT_TIME_TO_LIVE` = 120, `DEFAULT_TIME_TO_IDLE` = 120, `CACHENAME_FEATURES` = "dragonriderCacheFeatures", `CACHENAME_PROPERTIES` = "dragonriderCacheProperties".
- `package-info.java` - package javadoc.

## Notes for agents
- The wrapper also redeclares the cache name constants (duplicated with the constants class).
