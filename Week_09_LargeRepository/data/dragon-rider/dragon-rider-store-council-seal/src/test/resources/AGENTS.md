<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/test/resources

## Purpose
Test fixtures for the module's tests.

## Contents
- `dragon-rider.xml` - sample dragon-rider configuration (schema `dragon-rider-1.4.0.xsd`): features `AwesomeFeature`, `first` (with roles and custom properties such as `ppint`, `digitValue`, `regionIdentifier`), groups `GRP0` (`second`) and `GRP1` (`forth` with an `ExpressionFlipStrategy` `third | second`, and `third`), plus global properties `a`-`g`.

## Subfolders
None.

## Notes for agents
- The tests call `importPropertiesFromXmlFile("dragonrider.xml")` (no hyphen), while this file is named `dragon-rider.xml`; the tests are `@Ignore`d so the mismatch is not exercised.
