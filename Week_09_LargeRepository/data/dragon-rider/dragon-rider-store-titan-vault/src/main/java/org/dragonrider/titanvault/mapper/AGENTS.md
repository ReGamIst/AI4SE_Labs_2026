<!-- Created by Claude Code (claude-sonnet-5-5) -->

# mapper

## Purpose
Converts dragon-rider domain objects to and from Couchbase-style `JsonDocument`s for the TitanVault stores.

## Contents
- `FeatureTitanVaultMapper.java` - implements `FeatureMapper<JsonDocument>`; `fromStore` parses with `FeatureJsonParser`, `toStore` builds a `JsonDocument` keyed by feature uid.
- `PropertyTitanVaultMapper.java` - implements `PropertyMapper<JsonDocument>`; same pattern using `PropertyJsonParser`, keyed by property name.

## Notes for agents
- Both `toStore` methods add a `_class` field (canonical name of `Feature` / `Property`) to the JSON.
- Both return null for null input; JSON failures are wrapped in `FeatureAccessException` (the property mapper reuses the message "Cannot parse the feature").
