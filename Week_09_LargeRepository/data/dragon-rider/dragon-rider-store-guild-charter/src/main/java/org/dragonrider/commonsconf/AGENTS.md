<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md — org.dragonrider.commonsconf (main)

## Purpose
Bridges dragon-rider property stores and Apache Commons Configuration (the "guild charter" adapter), in both directions.

## Contents
- `DragonCharter.java` — `DragonCharter extends AbstractConfiguration`; exposes a dragon-rider `PropertyStore` as a Commons `Configuration`. Constructors: no-arg and `DragonCharter(PropertyStore)`. Overrides `subset`, `getProperties`, `isEmpty`, `containsKey`, `addProperty`/`addPropertyDirect`, `setProperty`, `clearProperty`, `clear`, `getProperty`, `getKeys()`/`getKeys(prefix)`, and all typed getters (`getBoolean`, `getInt`, `getString`, `getList`, `getStringArray`, `getBigDecimal`, ...). Store accessors: `dragonriderStore()`, `getDragonRiderStore()`, `setDragonRiderStore(PropertyStore)`.
- `PropertyStoreGuildCharter.java` — `PropertyStoreGuildCharter extends AbstractPropertyStore`; exposes a Commons `Configuration` as a dragon-rider property store. Constructors: no-arg and `(Configuration)`. Implements `existProperty`, `deleteProperty`, `listPropertyNames`, `createProperty(Property<T>)`, `readProperty`, `readAllProperties`, `clear`; accessors `getConfiguration()`/`setConfiguration(Configuration)`.

## Notes for agents
- The two classes are mirror adapters; wrong-typed reads in `DragonCharter` surface as `InvalidPropertyTypeException` (see tests).
- Both live in the same package, so no cross-package wiring is needed.
