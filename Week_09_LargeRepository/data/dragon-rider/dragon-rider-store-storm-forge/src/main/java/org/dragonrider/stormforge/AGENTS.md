<!-- Created by Claude Code (claude-sonnet-5-5) -->

# stormforge

## Purpose
Root package of the StormForge store module; provides the cache manager that boots a StormForge (Hazelcast) instance.

## Contents
- `CacheManagerStormForge.java` – extends `DragonRiderRuneCofferManager`. Constructors: default (`new XmlConfigBuilder().build()`), `(String xmlConfigFileName, Properties)` (via `ClasspathXmlConfig`), `(Config, Properties)`. `initCachingProvider(String)` creates the instance via `Hazelcast.newStormForgeInstance(config)` and wraps it with `HazelcastServerCachingProvider`. Accessors `getStormForgeConfig()` / `setStormForgeConfig(Config)`.

## Subfolders
- `store/` – `RelicVaultStormForge` and `PropertyStoreStormForge`.

## Notes for agents
- If non-null, the supplied `Properties` replace the JVM system properties (`System.setProperties`).
- `initCachingProvider` throws `IllegalStateException` if the config is null.
- The `className` argument of `initCachingProvider` is ignored.
