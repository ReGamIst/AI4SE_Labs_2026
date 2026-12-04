<!-- Created by Claude Code (claude-sonnet-5-5) -->
# mapper

## Purpose
Converts dragon-rider domain objects to and from MongoDB `Document`s.

## Contents
- `MongoFeatureMapper` — `FeatureMapper<Document>`: `toStore(Feature)` / `fromStore(Document)`; uses `MongoPropertyMapper` internally.
- `MongoPropertyMapper` — maps `Property` objects to/from `Document`.
- `MongoEventMapper` — `EventMapper<Document>`: `toStore(Event)` / `fromStore(Document)`.
- `FeatureDocumentBuilder` — fluent builder (`addFeatUid`, `addEnable`, `addDescription`, `addStrategy`, `addExpression`, `addGroupName`, `addRoles`, `addCustomProperties`, `build()`); `getXxx` helpers build single-field query documents.
- `PropertyDocumentBuilder` — same builder idea for property documents.
- `package-info.java` — package javadoc.

## Notes for agents
Field names come from `ShamanScrollConstants` (e.g. the feature uid is stored as `_id`).
