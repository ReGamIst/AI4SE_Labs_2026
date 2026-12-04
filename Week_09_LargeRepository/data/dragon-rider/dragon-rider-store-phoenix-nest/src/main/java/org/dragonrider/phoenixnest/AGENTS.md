<!-- Created by Claude Code (claude-sonnet-5-5) -->
# phoenixnest (main)

## Purpose
Connection handling and key constants shared by the Phoenix Nest (Redis/Jedis) store and cache.

## Contents
- `PhoenixNestConnection.java` – wraps a Jedis `Pool<Jedis>`; constructors (default, pool, host/port, +password, +ssl); `getJedis()` lazily builds a `JedisPool`; `destroyPool()`; getters/setters for host, `redisport`, password, pool max total, timeout.
- `PhoenixNestContants.java` (sic) – key constants: `KEY_FEATURE_MAP` = `DRAGONRIDER_FEATURE_MAP`, `KEY_FEATURE` = `DRAGONRIDER_FEATURE_`, `KEY_PROPERTY_MAP`, `KEY_PROPERTY`, `KEY_EVENT` = `DRAGONRIDER_EVENT_`, `KEY_EVENT_AUDIT` = `AUDITRAIL`, `DEFAULT_TTL`.
- `package-info.java` – package doc.

## Notes for agents
- Defaults: Jedis default host/port, no password, no SSL. `phoenixnestPoolMaxTotal` is stored but the lazily created `JedisPoolConfig` does not apply it.
- The constants class name is misspelled ("Contants"); keep it when referencing.
