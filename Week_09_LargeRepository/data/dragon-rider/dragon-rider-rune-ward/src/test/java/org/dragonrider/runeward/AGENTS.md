<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/runeward

## Purpose
Tests for the `org.dragonrider.runeward` package: advisor tests at this level, fixtures and scenarios in subfolders.

## Contents
- `FeatureAdvisorTest.java`, `FeatureAdvisorBisTest.java` - Spring JUnit4 tests of `FeatureAdvisor`.

## Subfolders
- `cglib/` - same checks with CGLIB proxies (profile `cglib`).
- `tag/` - autowiring annotation post-processor tests.
- `test/` - fixture beans and scenario tests (context, goodbye, greeting, limit, noalterbean, noannotation, service, wholeclass, exception).

## Notes for agents
- Tests reference `classpath:applicationContext-dragonrider-runeward-test.xml`, but the file in `src/test/resources` is named `applicationContext-dragon-rider-rune-ward-test.xml` (names appear altered); check before running tests.
