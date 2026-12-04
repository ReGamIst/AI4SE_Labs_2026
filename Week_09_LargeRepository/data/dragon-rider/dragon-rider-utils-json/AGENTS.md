<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-utils-json

## Purpose
Maven module providing JSON (Jackson) serialization and parsing of dragon-rider Features, Events and Properties, plus JSON-string implementations of the core store mappers.

## Contents
- `pom.xml` – module `dragon-rider-utils-json`, parent `dragon-rider-parent`; depends on `dragon-rider-core`, `jackson-databind`, and (test) `dragon-rider-test`, `junit`.

## Subfolders
- `src/` – Maven layout: `main` (parsers, mappers) and `test` (JUnit tests, XML fixture).

## Notes for agents
- Entry points: `FeatureJsonParser`, `EventJsonParser`, `PropertyJsonParser` (static methods) and `JsonString*Mapper` classes.
