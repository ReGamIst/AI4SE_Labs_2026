<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/main/java/org/dragonrider/emberledger

## Purpose
Integrates dragon-rider `PropertyStore` with Netflix Archaius (the "ember ledger"), in both directions.

## Contents
- `PropertyStoreEmberLedger` - extends `PropertyStoreGuildCharter` (commons-configuration based store). Constructors take an `AbstractConfiguration` (e.g. a `DynamicConfiguration`) or a `PropertyStore` (wrapped in `DragonCharter`). Installs the configuration into Archaius `ConfigurationManager` if none is installed yet.
- `DragonRiderPolledConfigurationSource` - implements Archaius `PolledConfigurationSource`; `poll(...)` reads `readAllProperties()` from a `PropertyStore`, converts each value with `asString()` and returns `PollResult.createFull`. Has a no-arg constructor plus `get/setDragonRiderStore`.

## Notes for agents
- `poll` throws `IllegalStateException` if the store is null.
- Every value is a String once polled (commons-configuration limitation), so typing is lost.
- `ConfigurationManager.install` happens only if none is installed; later instances do not replace it.
- `PropertyStoreGuildCharter` and `DragonCharter` come from the dragon-rider-store-guild-charter module.
