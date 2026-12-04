<!-- Created by Claude Code (claude-sonnet-5-5) -->
# json package

## Purpose
Static Jackson-based parsers/serializers that convert dragon-rider Features, Events and Properties to and from JSON strings.

## Contents
- `DragonRiderCustomObjectMapper.java` – custom Jackson ObjectMapper wrapper (public no-arg constructor).
- `FeatureJsonParser.java` – `parseFeature`, `parseFeatureArray`, `featureArrayToJson`, `parsePermissions`, `parseFlipStrategyAsJson`, `parseFlipStrategy(uid, Map)` (toggle doctrine / flip strategy).
- `EventJsonParser.java` – `parseEvent`, `parseEventArray`, `eventArrayToJson`.
- `PropertyJsonParser.java` – `parseProperty`, `parsePropertyArray`, `parsePropertyMap`; constant `FIXED_VALUES = "fixedValues"`. Final class.
- `package-info.java` – package Javadoc ("Parser to help parsing features into JSON").

## Subfolders
None.

## Notes for agents
- Parsers are static utility classes; the test suite expects invalid JSON to raise `IllegalArgumentException`.
- Used by the `mapping` package.
