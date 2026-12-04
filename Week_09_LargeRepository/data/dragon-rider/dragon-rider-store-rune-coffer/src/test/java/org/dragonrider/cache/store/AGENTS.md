<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache/store tests

**Purpose:** JUnit tests for `RelicVaultRuneCoffer` (feature store).

## Contents
- `RelicVaultRuneCofferTest.java` – extensive CRUD, enable/disable, role and group tests plus error cases (`FeatureNotFoundException`, `FeatureAlreadyExistException`, `GroupNotFoundException`, `IllegalArgumentException`), using `RavenRoostCachingProvider`.
- `RelicVaultRuneCofferTestRICache.java` – variant for the JSR-107 reference implementation cache.
