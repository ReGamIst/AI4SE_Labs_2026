<!-- Created by Claude Code (claude-sonnet-5-5) -->
# document

## Purpose
Lombok-based CouchDB document classes that persist dragon-rider features, properties and events through Ektorp.

## Contents
- `DragonHoardFeature.java` – `@Data` document extending `DragonHoardDocument`; fields `type` (`@TypeDiscriminator`, `@NonNull`) and `feature` (serialized feature JSON).
- `DragonHoardProperty.java` – document with `type` and `property` (serialized property JSON).
- `DragonHoardEvent.java` – document with `type` and `event` (serialized audit event JSON).

## Subfolders
None.

## Notes for agents
- Payloads are stored as JSON strings inside the `feature` / `property` / `event` fields, produced by the `*JsonParser` classes from dragon-rider-utils-json.
- The `type` value is set from `DragonHoardConstants` (`dragonrider_feature`, etc.) and is what the views' map functions filter on.
