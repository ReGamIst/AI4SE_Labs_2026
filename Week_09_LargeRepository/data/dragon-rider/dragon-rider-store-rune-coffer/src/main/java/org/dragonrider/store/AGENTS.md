<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store package

**Purpose:** JSR-107 (JCache) backed implementations of the dragon-rider feature and property stores.

## Contents
- `RelicVaultRuneCoffer.java` – feature store (extends `AbstractRelicVault`): create/read/update/delete, enable/disable, grantRoleOnFeature/removeRoleFromFeature, group operations; data lives in the manager's features cache.
- `PropertyStoreRuneCoffer.java` – property store (extends `AbstractPropertyStore`): createProperty, readProperty, updateProperty, deleteProperty, readAllProperties, listPropertyNames, clear.
- `package-info.java` – package declaration only.

## Notes for agents
- Both constructors take either a `DragonRiderRuneCofferManager` or a caching-provider class name (String).
- Exceptions: `FeatureNotFoundException`, `FeatureAlreadyExistException`, `GroupNotFoundException`, `PropertyNotFoundException`, `PropertyAlreadyExistException`.
- Group operations (`readGroup`, `existGroup`, `readAllGroups`) scan all features via `readAll()`; there is no group index.
- enable/disable/role/group changes are read-modify-write via `update`, not atomic.
