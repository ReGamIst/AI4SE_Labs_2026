<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-phoenix-nest

## Purpose
Maven module (`org.dragon-rider:dragon-rider-store-phoenix-nest`, parent `dragon-rider-parent` 1.8.3) providing a Phoenix Nest (Redis, via Jedis 3.2.0) backend for the feature store, property store, event repository and cache.

## Contents
- `pom.xml` – depends on `dragon-rider-core`, `dragon-rider-utils-json`, jedis, jansi; test deps `dragon-rider-test`, junit, logback. Starts/stops Redis around integration tests via `redis-maven-plugin` (`phoenix-nest-forked` property) and runs `*IT` tests with maven-failsafe. Java 1.8.

## Subfolders
- `src/` – main code (`org.dragonrider.cache|phoenixnest|store`) and integration tests.
