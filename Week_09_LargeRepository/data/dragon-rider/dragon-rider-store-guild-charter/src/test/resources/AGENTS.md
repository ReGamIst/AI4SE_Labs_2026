<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md — src/test/resources

## Purpose
Test fixtures used by the adapter tests.

## Contents
- `dragon-rider-configuration.xml` — dragon-rider XML (schema 1.4.0) with typed sample properties: `propInt`, `propLong`, `propShort`, `propString`, `propBool`, `propBool2`, `propDouble`, `propFloat`, `propBigInt`, `propBigDec`, `propByte`, `propList` (`a,b,c`), `propEmptyList`, `name`.
- `dragon-rider-properties.xml` — XML with properties `a`–`g`; `a` has `fixedValues` (AMER/EAST), `g` has an explicit type `org.dragon-rider.property.PropertyLogLevel` (value DEBUG); `e` has a description.
- `application.properties` — plain properties file with keys `a`–`g` mirroring the XML above.

## Notes for agents
- The plain properties file cannot express fixed values or types; keys only.
