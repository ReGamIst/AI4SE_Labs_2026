<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/test/resources

## Purpose
Test fixtures that seed the in-memory property store used by the ember-ledger tests.

## Contents
- `dragon-rider-properties.xml` - dragon-rider XML (schema 1.4.0) defining properties `a`..`g` (`a` has fixedValues AMER/EAST; `g` is a `PropertyLogLevel` set to DEBUG).
- `dragon-rider-configuration.xml` - typed sample properties (`propInt`, `propLong`, `propBool`, `propDouble`, `propList`, `propEmptyList`, `name`, ...).
- `application.properties` - flat key=value version of `a`..`g` (its comment says it cannot reflect the whole XML file).

## Notes for agents
- Tests load `dragonrider-properties.xml` (no hyphen in "dragonrider") via `InMemoryPropertyStore`, while the file here is `dragon-rider-properties.xml`; the name is resolved by code outside this module.
