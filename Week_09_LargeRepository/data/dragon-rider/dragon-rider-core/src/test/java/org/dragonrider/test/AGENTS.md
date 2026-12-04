<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test

## Purpose
Main JUnit test package for the core library, with shared base classes and per-area subpackages.

## Contents
- `AbstractDragonRiderTest.java`, `AssertDragonRider.java`, `TestConstantsDragonRider.java` — shared base, assertions and constants.
- `DragonRiderTest.java`, `DragonRiderInitializationTest.java`, `DragonRider_autocreate_multithreaded_Test.java` — facade tests.
- `FeatureTest.java` — `Feature` model.
- `DefinedPermissionSecurityManager.java` — test `AuthorizationsManager` with fixed permissions.

## Subfolders
- `audit/`, `cache/`, `parser/`, `property/`, `security/`, `store/`, `strategy/`, `utils/`, `web/` — tests per library area.
