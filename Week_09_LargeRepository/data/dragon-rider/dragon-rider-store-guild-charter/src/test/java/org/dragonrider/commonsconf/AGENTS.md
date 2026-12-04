<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md — org.dragonrider.commonsconf (test)

## Purpose
JUnit 4 tests for the Commons Configuration adapters in the main package.

## Contents
- `DragonCharterTest.java` — tests `DragonCharter`: `subset`, `getProperties`, null values, add/set/clear property, `getKeys` (including empty/null), and every typed getter with OK, KO (`InvalidPropertyTypeException` expected) and default-value cases.
- `PropertyStoreGuildCharterTest.java` — tests `PropertyStoreGuildCharter` on its own.
- `GuildCharterWithPropertyStoreTest.java` — tests the two adapters combined/round-tripped.

## Notes for agents
- Fixtures come from `src/test/resources` (property values such as `propInt`, `propBool`, `propList`).
