<!-- Created by Claude Code (claude-sonnet-5-5) -->
# META-INF (test resources)

## Purpose
Holds the KIE module descriptor used by tests that initialise the rule engine from a kbase name.

## Contents
- `kmodule.xml` — declares kbase `SampleDRAGONRIDEROracleBrewtrategy` (packages="") with ksession `dragon-riderOracleBrewStrategy`.

## Notes for agents
- The ksession name must match the `basename` passed to `DragonRiderOracleBrewToggleDoctrine` / `DragonRiderOracleBrewService.initFromBaseName`.
