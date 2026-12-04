<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-webapi

## Purpose
Maven module (`org.dragon-rider:dragon-rider-webapi`, jar, parent `dragon-rider-parent` 1.8.3) providing the JAX-RS/Swagger REST API for administering Dragon Rider features, groups, properties and monitoring.

## Contents
- `pom.xml` – depends on `dragon-rider-core`, `jsr311-api` (optional), swagger annotations/jaxrs and Jackson annotations; sets `license.licenseResolver` to `../src/license`.

## Subfolders
- `src/` – sources (`src/main/java/org/dragonrider/web/api`); no tests.

## Notes for agents
- `jsr311-api` is marked optional, so JAX-RS is expected to be supplied by the runtime.
- Endpoints are all rooted at `/dragonrider`; see `src/main/java/org/dragonrider/web/api/resources/AGENTS.md`.
