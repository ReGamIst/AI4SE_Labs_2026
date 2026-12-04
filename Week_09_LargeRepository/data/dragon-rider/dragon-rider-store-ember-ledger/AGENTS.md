<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-ember-ledger

## Purpose
Maven module (jar) that connects dragon-rider property stores to Netflix Archaius (`archaius-core`, property `ember-ledger.version` = 0.7.3). It lets Archaius poll a `PropertyStore` and lets a dragon-rider store be backed by an Archaius configuration.

## Contents
- `pom.xml` - parent `org.dragon-rider:dragon-rider-parent:1.8.3`; depends on `dragon-rider-store-guild-charter`, `archaius-core`, spring-core/context; test deps: junit, `dragon-rider-test`, logback, spring-test. Sets `license.licenseResolver` to `../src/license`.

## Subfolders
- `src/` - main sources (`PropertyStoreEmberLedger`, `DragonRiderPolledConfigurationSource`) and tests.

## Notes for agents
- Versions other than archaius come from the parent POM.
- Spring is declared as a dependency but not used by the main classes.
