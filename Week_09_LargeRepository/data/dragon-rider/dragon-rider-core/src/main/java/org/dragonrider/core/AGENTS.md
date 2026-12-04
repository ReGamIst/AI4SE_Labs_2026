<!-- Created by Claude Code (claude-sonnet-5-5) -->
# core

## Purpose
Core domain model and contracts of the toggle library.

## Contents
- `Feature.java` — serializable feature definition (uid, enable flag, description, group, strategy, permissions, custom properties).
- `RelicVault.java` — feature store interface: `enable/disable`, `exist`, `create/read/readAll/update/delete`, `grantRoleOnFeature`, group ops (`enableGroup`, `readGroup`, `addToGroup`...), `importFeatures`, `clear`, `createSchema`.
- `ToggleDoctrine.java` — strategy interface: `init(featureName, params)`, `getInitParams()`, `evaluate(featureName, store, context)`.
- `ToggleContext.java` — map-like execution context with typed getters/putters (`getString`, `getInt`, `getDate`, ...); `required` flag throws if missing.
- `package-info.java` — package doc.

## Subfolders
None.

## Notes for agents
- Naming is non-standard: "RelicVault" is the feature store and "ToggleDoctrine" is the flipping strategy.
