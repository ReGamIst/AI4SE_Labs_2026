<!-- Created by Claude Code (claude-sonnet-5-5) -->
# mapping package

## Purpose
Implementations of the core store-mapper interfaces that use JSON strings as the storage representation.

## Contents
- `JsonStringFeatureMapper.java` – `FeatureMapper<String>`: `toStore(Feature)` / `fromStore(String)`.
- `JsonStringEventMapper.java` – `EventMapper<String>`: `toStore(Event)` / `fromStore(String)`.
- `JsonStringPropertyMapper.java` – `PropertyMapper<String>`: `toStore(Property<?>)` / `fromStore(String)`.

## Subfolders
None.

## Notes for agents
- The mapper interfaces come from dragon-rider-core; (de)serialization is delegated to the parsers in `org.dragonrider.utils.json`.
