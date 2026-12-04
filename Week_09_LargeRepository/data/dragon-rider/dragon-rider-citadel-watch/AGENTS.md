<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-citadel-watch

## Purpose
Maven module (`jar`, parent `org.dragon-rider:dragon-rider-parent` 1.8.3) that exposes DragonRider feature toggles as Spring JMX MBeans ("CITADELWATCH").

## Contents
- `pom.xml` — depends on `dragon-rider-core` and `spring-context`; test deps: junit, `dragon-rider-test`, spring-test, logback.
- `README.md` — describes the MBean (attribute `getFeaturesStatus`, enable/disable/role operations) and two Spring XML setups (new `MBeanExporter`, or component-scan only).

## Subfolders
- `src/` — main and test sources.

## Notes for agents
- README documents ObjectName `org.dragon-rider.citadel-watch:type=DRAGONRIDER`, but the code annotates `org.dragonrider.citadelwatch:type=DRAGONRIDER`; README method names (e.g. `getFeatureAuthRoles`) also differ from the code (`getPermissions`).
