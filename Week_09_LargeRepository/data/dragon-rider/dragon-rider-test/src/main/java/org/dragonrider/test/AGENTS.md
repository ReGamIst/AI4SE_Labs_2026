<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test (main)

Shared test toolkit published as a main-source module: assertions, constants and abstract contract-test bases.

## Contents
- `AssertDragonRider.java` — fluent assertion helper wrapping a `DragonRider`; methods like `assertThatFeatureExist`, `assertThatFeatureFlipped`, `assertThatFeatureIsEnabled`, `assertThatFeatureHasRole`, `assertThatFeatureIsInGroup`, `assertThatFeatureHasProperty`, `assertThatStoreHasSize`, `assertThatGroupHasSize`, `assertThatCurrentUserIsAllowedOnFeature`; each returns `this`. `setPause`/`waitSomeSeconds` for async waits.
- `TestsDragonRiderConstants.java` — shared constants: feature names (`F1`..`F4`, `AWESOME`), groups (`G0`,`G1`), roles, `EXPECTED_FEATURES_NUMBERS = 5`, `TEST_FEATURES_FILE`.
- `package-info.java` — package docs.

## Subfolders
- `audit/` — event repository test base.
- `cache/` — cache manager test base.
- `propertystore/` — property store test base.
- `security/` — `DefaultAuthorisationManager`.
- `store/` — feature store (`RelicVault`) test base.

## Notes for agents
- `TEST_FEATURES_FILE` is `test-dragonrider-features.xml`, whereas the resource in `src/main/resources` is named `test-dragon-rider-features.xml` — check the name before relying on it.
