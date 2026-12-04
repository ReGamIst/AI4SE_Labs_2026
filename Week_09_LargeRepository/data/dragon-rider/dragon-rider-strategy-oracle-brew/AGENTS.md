<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-strategy-oracle-brew

## Purpose
Maven module (jar, parent `dragon-rider-parent` 1.8.3) providing a DragonRider toggle strategy that evaluates features via a Drools/KIE rule engine ("OracleBrew").

## Contents
- `pom.xml` — depends on `dragon-rider-core` and `drools-core`/`drools-compiler` (`oracle-brew.version` 6.3.0.Final); license resolver points to `../src/license`.

## Subfolders
- `src/` — main sources (`DragonRiderOracleBrewToggleDoctrine`, `DragonRiderOracleBrewService`, `DragonRiderOracleBrewRequest`) and tests.

## Notes for agents
- Two init modes: kbase/ksession name via `META-INF/kmodule.xml`, or a set of DRL files. See `src/main/java/org/dragonrider/oraclebrew/AGENTS.md`.
