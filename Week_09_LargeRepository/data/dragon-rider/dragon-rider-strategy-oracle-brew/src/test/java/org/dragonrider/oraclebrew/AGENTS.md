<!-- Created by Claude Code (claude-sonnet-5-5) -->
# oraclebrew (test package)

## Purpose
JUnit tests for the OracleBrew toggle doctrine, covering both init modes (kbase name vs DRL files) and both config styles (programmatic vs XML).

## Contents
- `DragonRiderOracleBrewKBaseProgrammatic.java` — builds the doctrine from a kbase/ksession name in code.
- `DragonRiderOracleBrewKBaseXml.java` — loads `dragonrider-kbase.xml` via `new DragonRider(...)`.
- `DragonRiderOracleBrewDRLFilesProgrammatic.java` — `new DragonRiderOracleBrewToggleDoctrine(Util.set("dragonriderOracleBrewSample.drl"))`.
- `DragonRiderOracleBrewDRLFilesXml.java` — loads `dragonrider-drl.xml`.

## Notes for agents
- The service is a JVM-wide singleton initialised once, so tests in the same JVM share the first-initialised session.
