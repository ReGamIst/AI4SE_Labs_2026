<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/test/resources

## Purpose
Test fixtures: DragonRider XML configs and a sample DRL rule file for the OracleBrew (Drools) strategy.

## Contents
- `dragon-rider-kbase.xml` — feature `f1` using `DragonRiderOracleBrewToggleDoctrine` with param `basename=dragon-riderOracleBrewStrategy`.
- `dragon-rider-drl.xml` — feature `f1`, same doctrine, param `ruleFiles=dragon-riderOracleBrewSample.drl`.
- `dragon-riderOracleBrewSample.drl` — rule `f1_checkSampleThreshold` (mvel): for a request with featureName=="f1" and evaluated==false, sets evaluated=true, toggled=true; declares global `store` (RelicVault).

## Subfolders
- `META-INF/` — `kmodule.xml` for kbase-name initialisation.

## Notes for agents
- Test classes reference "dragonrider-kbase.xml", "dragonrider-drl.xml" and "dragonriderOracleBrewSample.drl" (no hyphen in "dragonrider"), while the files here use "dragon-rider". The DRL/XML also use hyphenated package and class names (e.g. `org.dragon-rider...`). Check these when resource loading fails.
