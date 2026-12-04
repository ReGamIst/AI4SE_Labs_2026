<!-- Created by Claude Code (claude-sonnet-5-5) -->
# resources (tests)

## Purpose
Test/demo configuration for the CLI; also on the exec-plugin classpath (`mvn exec:java`).

## Contents
- `dragon-rider-herald-hall-config.xml` — Spring beans: `AUTHORIZED_USERS` util:map (admin/admin, clu/clu), environment bean `dev` (a `DragonRider` loading the features file, `enableAudit=true`) and `int` (uses `INT.STORE`, an in-memory relic vault).
- `dragon-rider-herald-hall-features.xml` — sample `<dragon-rider>` config: features `AwesomeFeature`, `first` (custom properties), groups `GRP0`/`GRP1` with `second`, `forth` (expression flip strategy `third | second`), `third`; plus global `<properties>` a–g.
- `main.cmd` — Windows batch launcher: needs `JAVA_HOME` and `DRAGONRIDER_HOME`, builds a classpath of `lib/*.jar` plus `./conf`, runs `MainHeraldHall`.

## Notes for agents
- `MainHeraldHall` loads `dragonrider-heraldhall-config.xml`, but the file here is named `dragon-rider-herald-hall-config.xml`; check the name when wiring or running.
