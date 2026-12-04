<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-spring-sky-charter

## Purpose
Maven module integrating DragonRider with Spring Cloud Config: exposes DragonRider properties as a Spring Cloud bootstrap property source and provides a read-only property store backed by a Spring `PropertySource`.

## Contents
- `pom.xml` - jar module, parent `org.dragon-rider:dragon-rider-parent:1.6.6-SNAPSHOT`. Depends on `dragon-rider-spring-boot-starter`, `dragon-rider-utils-json`, `spring-cloud-config-server` (`${spring.sky-charter.version}` = 1.4.6), commons-logging, plus test deps (junit, dragon-rider-test, logback, spring-test).
- `.springBeans` - Eclipse Spring IDE metadata.

## Subfolders
- `src/` - sources; only `main/` exists (classes under `org.dragonrider.spring.skycharter`: `source`, `store`).

## Notes for agents
- Work-in-progress code: `DragonRiderEnvironmentRepository.findOne` is a stub, `application.properties` is empty, and `spring.factories` has a mismatched class name (see `src/main/resources/META-INF/AGENTS.md`). No tests are present.
