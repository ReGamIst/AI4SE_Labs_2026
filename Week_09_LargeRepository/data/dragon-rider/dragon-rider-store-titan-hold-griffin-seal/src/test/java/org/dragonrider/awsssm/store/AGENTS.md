<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (test)

**Purpose:** Tests for `PropertyStoreTitanHoldGRIFFINSEAL`.

## Contents
- `PropertyStoreTitanHoldGRIFFINSEALTest.java` — extends `PropertyStoreTestSupport` (from `dragon-rider-test`); whole class is `@Ignore`d. Uses a store at `/Dev/dragonrider`; checks bad paths ("Toto", "/Toto/") throw `IllegalArgumentException`; overrides `readOKFixed`, `updateOK`, `clear`; skips `updateKOInvalidValue` and `updateOKProperties` (all values are Strings).
- `PropertyStoreTitanHoldGRIFFINSEALIT.java` — integration test with the same setup plus `loadXML` / `loadXMLNotExist` for `loadFromXMLFile`; also `@Ignore`d; needs real AWS credentials and region in the environment.

## Notes for agents
- Both tests hit a real Parameter Store (no mocks, despite mockito being a dependency) and are disabled by default; remove `@Ignore` and configure AWS credentials to run.
- `setUp` creates `a`="AMER" and `b`="12"; `tearDown` calls `clear()`.
- The IT's `loadXML` loads `dragonrider-properties.xml`, but the resource present is `dragon-rider-properties.xml` — a name mismatch.
