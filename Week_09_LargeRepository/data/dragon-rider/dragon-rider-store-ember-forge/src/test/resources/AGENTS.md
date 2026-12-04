<!-- Created by Claude Code (claude-sonnet-5-5) -->
# resources (test)

## Purpose
Test fixture data for the EmberForge store tests.

## Contents
- `dragon-rider.xml` - DragonRider config (schema `dragon-rider-1.4.0.xsd`, referenced as `../../main/resources/...`, which is not in this module). Its `<features>` section defines `AwesomeFeature`, `first` (role USER plus custom properties `ppint`, `ppdouble`, `ppboolean`, `ppstring`, `ppListInt`, `myLogLevel`, `digitValue` and `regionIdentifier`, some with `fixedValues`), `second` in group `GRP0`, and `forth` and `third` in group `GRP1`. `forth` uses `ExpressionFlipStrategy` with the expression `third | second`. Its `<properties>` section defines `a` to `g`.

## Notes for agents
- Edits here change the expected data for every store test. The file has the same shape as the one in dragon-rider-core.
