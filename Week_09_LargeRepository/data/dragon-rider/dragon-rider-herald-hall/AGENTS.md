<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-herald-hall

## Purpose
Maven module providing an interactive command-line interface ("herald hall") to administer DragonRider feature toggles and properties across environments (e.g. `connect dev -u admin -p admin`).

## Contents
- `pom.xml` — artifact `dragon-rider-herald-hall`, parent `dragon-rider-parent` 1.8.3; deps: jansi 1.11, dragon-rider-rune-ward, dragon-rider-store-rune-coffer, commons-cli, commons-lang, logback, jcl-over-slf4j, junit (test). Configures exec-maven-plugin (classpath includes `src/test/resources`) and `license.licenseResolver` pointing to `src/license`.
- `README.md` — usage: `mvn clean compile exec:java`, then `connect dev -u admin -p admin`.

## Subfolders
- `src/` — main sources, tests, license settings.

## Notes for agents
- The exec plugin's `mainClass` is `org.dragon-rider.herald-hall.MainHeraldHall`, which does not match the real package `org.dragonrider.heraldhall`.
