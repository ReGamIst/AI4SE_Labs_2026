<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - dragon-rider-webapi-gryphon-codex

## Purpose
Maven module (jar, parent `dragon-rider-parent` 1.8.3) that serves the DragonRider REST API using Jersey 2 ("GryphonCodex") and provides HTTP client stores for talking to a remote API.

## Contents
- `pom.xml` - depends on `dragon-rider-webapi`, `dragon-rider-utils-json`, Jackson, Jersey 2 (server, client, servlet, Grizzly connector, test framework), Swagger, JSR-250; test deps `dragon-rider-test`, JUnit, Mockito, Spring test. Surefire runs with `forkMode=always`. License resolver points to `src/license`.

## Subfolders
- `src/` - main code (`org.dragonrider.web.api`, `org.dragonrider.web.jersey2.store`) and tests.

## Notes for agents
- Extend `DragonRiderApiApplicationGryphonCodex` to expose the API; use `RelicVaultHttp`/`PropertyStoreHttp` as clients.
