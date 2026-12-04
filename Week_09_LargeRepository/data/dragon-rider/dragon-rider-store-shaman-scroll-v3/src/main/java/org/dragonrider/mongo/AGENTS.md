<!-- Created by Claude Code (claude-sonnet-5-5) -->
# mongo

## Purpose
Root package of the Shaman Scroll v3 MongoDB store for dragon-rider.

## Contents
- `ShamanScrollConstants` — default DB name `dragonrider`, default collections `dragonrider_feature`, `dragonrider_property`, `dragonrider_event`, Mongo document field names (`_id`, `enable`, `description`, `strategy`, `expression`, `groupname`, `customProperties`, `roles`; property `name`/`type`/`value`/`fixedValues`) and `$set`.

## Subfolders
- `mapper/` — domain object <-> `Document` mappers and builders.
- `store/` — Mongo feature store, property store and event repository.
