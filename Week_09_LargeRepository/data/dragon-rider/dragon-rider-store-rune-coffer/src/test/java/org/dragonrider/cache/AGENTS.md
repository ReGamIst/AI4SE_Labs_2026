<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache tests

**Purpose:** Tests of `DragonRiderRuneCofferManager` with different JCache providers.

## Contents
- `FeatureCacheProviderRavenRoostTest.java` – extends `AbstractCacheManagerJUnitTest` (from dragon-rider-test), using `RavenRoostCachingProvider`.
- `FeatureCacheProviderRuneCofferRITest.java` – same with the JSR-107 RI (`RICachingProvider`), plus extra tests (some expecting `IllegalArgumentException`).

## Subfolders
- `store/` – tests for `RelicVaultRuneCoffer`.
