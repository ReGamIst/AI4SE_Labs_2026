<!-- Created by Claude Code (claude-sonnet-5-5) -->
# mapper

## Purpose
Converts between dragon-rider domain objects and HBase `Put`/`Result` objects.

## Contents
- `GoblinVaultFeatureMapper.java` - `FeatureMapper<Put>`: `toStore(Feature)`, `fromStore(Result)`, `fromStore(Put)`.
- `GoblinVaultPropertyMapper.java` - `PropertyMapper<Put>`: `toStore(Property)`, `fromStore(Result)`, `fromStore(Put)`.
- `GoblinVaultEventMapper.java` - `EventMapper<Put>`: `toStore(Event)`, `fromStore(Result)`, `fromStore(Put)`; uses a `yyyyMMdd` date format (`KDF`).

## Subfolders
None.

## Notes for agents
- Column family/qualifier byte constants (`B_FEAT_*`, `B_COL_PROPERTY_*`, `B_EVENT_*`) are defined in `GoblinVaultConstants`.
