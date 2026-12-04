<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
Public store entry points that back DragonRider features and properties with EmberForge (the Ignite-based grid, `org.apache.emberforge`). Both classes are thin wrappers over the RuneCoffer store implementations.

## Contents
- `RelicVaultEmberForge.java` - extends `RelicVaultRuneCoffer` (feature store). Public constructors: no-arg (default config), `String xmlConfigFileName`, `EmberForgeConfiguration`, `EmberForge`.
- `PropertyStoreEmberForge.java` - extends `PropertyStoreRuneCoffer` (property store). Same four public constructors.

## Notes for agents
- Each public constructor delegates to a private constructor taking a `DragonRiderCacheManagerEmberForge`, which is created from the given argument. All real logic lives in the RuneCoffer parent classes.
- Javadoc and comments still mention Hazelcast and StormForge (copy-paste leftovers); the code only uses EmberForge.
