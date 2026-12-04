<!-- Created by Claude Code (claude-sonnet-5-5) -->

# stormforge/store

## Purpose
Feature store and property store implementations backed by StormForge (Hazelcast), reusing the RuneCoffer JCache-based stores.

## Contents
- `RelicVaultStormForge.java` – extends `RelicVaultRuneCoffer`. Public constructors: `()`, `(String xmlConfigFileName, Properties)`, `(Config, Properties)`; the `CacheManagerStormForge` constructor is private.
- `PropertyStoreStormForge.java` – extends `PropertyStoreRuneCoffer`. Same constructors, but the `(CacheManagerStormForge)` one is public.

## Notes for agents
These classes contain no logic; all behavior is inherited from the `dragon-rider-store-rune-coffer` module. They only choose the cache manager.
