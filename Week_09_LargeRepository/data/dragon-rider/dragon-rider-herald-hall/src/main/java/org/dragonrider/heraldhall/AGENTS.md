<!-- Created by Claude Code (claude-sonnet-5-5) -->
# heraldhall

## Purpose
Interactive command-line interface ("dragonrider>" prompt) for operating DragonRider environments: list/toggle features, groups, roles, audit and properties.

## Contents
- `MainHeraldHall.java` — `main`: shows banner, creates the processor with Spring file `dragonrider-heraldhall-config.xml`, then loops reading stdin and calling `evaluate(line)`.
- `DragonRiderHeraldHallProcessor.java` — command dispatcher. `evaluate(String)` routes to not-connected commands (`help/?`, `list/ls`, `connect <env> [-u -p]`, `exit/quit`) or connected commands (`conf`, `features`, `properties`, `ls`, `enable/disable -f`, `enableGroup/disableGroup -g`, `addToGroup/removeFromGroup -f -g`, `grant/revoke -f -r`, `enableAudit/disableAudit`, `update -p -v`, `quit` = disconnect, `exit`). `parseSpringContext` loads all `DragonRider` beans as environments and the optional `AUTHORIZED_USERS` map bean.
- `DragonRiderHeraldHallOptions.java` — static factories of commons-cli `Options` per command (`connectOptions`, `enableFeatureOptions`, `enableGroupOptions`, `grantOptions`, `addGroupOptions`, `propertyOptions`).
- `DragonRiderHeraldHallDisplay.java` — rendering: banner, prompt, help texts, ASCII tables for environments, features, properties, and `displayConf`.
- `package-info.java` — package doc.

## Subfolders
- `ansi/` — ANSI colour/attribute console helpers and loggers.
- `util/` — OS detection.

## Notes for agents
- If `AUTHORIZED_USERS` is empty or absent, `connect` needs no credentials; otherwise `-u`/`-p` must match.
- `removeFromGroup` and `revoke` are routed to the same handlers as `addToGroup`/`grant`, which branch on the first argument. `exit` calls `System.exit(0)`.
- Commons-cli is imported as `org.apache.commons.heraldhall`; core types (`DragonRider`, `RelicVault`, `PropertyStore`) come from other modules.
- The pom exec plugin and `main.cmd` name the main class `org.dragon-rider.herald-hall.MainHeraldHall`, which differs from the actual package `org.dragonrider.heraldhall`.
