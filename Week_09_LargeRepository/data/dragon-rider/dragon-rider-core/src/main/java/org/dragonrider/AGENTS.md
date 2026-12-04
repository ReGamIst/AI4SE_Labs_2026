<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org/dragonrider

## Purpose
Root package of the library; holds the `DragonRider` facade and all feature subpackages.

## Contents
- `DragonRider.java` — main entry point. Constructors: no-arg, `(String xmlFile)`, `(InputStream)`. Key methods: `check(featureID[, ToggleContext])`, `checkOveridingStrategy`, `enable/disable`, `enableGroup/disableGroup`, `createFeature`, `createProperty`, `getFeature/getProperty`, `importFeatures/importProperties`, `exportFeatures`, `autoCreate`, `audit`, `cache`, `delete`, `createSchema`, `stop`, `set/removeCurrentContext`, setters for store, property store, authorizations manager, event repository/publisher.
- `package-info.java` — package doc.

## Subfolders
- `audit/` — event auditing and statistics. `cache/` — caching layer. `conf/` — XML parsing.
- `core/` — Feature, RelicVault, ToggleDoctrine, ToggleContext. `exception/` — runtime exceptions.
- `mapper/` — mapper interfaces. `property/` — typed properties and stores. `security/` — authorizations.
- `store/` — feature stores (in-memory, JDBC, key-value). `strategy/` — toggle strategies.
- `utils/` — helpers. `web/` — web configuration objects.

## Notes for agents
- `DragonRider` wires a `RelicVault` and `PropertyStore`, optionally wrapped by the audit proxies and cache proxy.
