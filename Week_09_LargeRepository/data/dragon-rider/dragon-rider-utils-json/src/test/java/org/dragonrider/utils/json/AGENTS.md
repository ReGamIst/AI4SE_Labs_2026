<!-- Created by Claude Code (claude-sonnet-5-5) -->
# json tests

## Purpose
JUnit 4 tests for the parsers and object mapper in `org.dragonrider.utils.json`.

## Contents
- `CustomObjectMapperTest.java` – `DragonRiderCustomObjectMapper` initialization.
- `FeatureJsonParserTest.java` – feature marshalling round-trips, arrays, flip strategy parsing, invalid/empty input.
- `EventJsonParserTest.java` – event marshalling, arrays, serialisation, invalid/empty input.
- `PropertyJsonParserTest.java` – property parsing, empty and invalid input.

## Subfolders
None.

## Notes for agents
- Invalid JSON cases assert `IllegalArgumentException`.
