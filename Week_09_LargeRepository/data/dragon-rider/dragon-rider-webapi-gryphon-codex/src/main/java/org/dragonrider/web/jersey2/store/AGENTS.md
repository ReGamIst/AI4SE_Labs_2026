<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - org.dragonrider.web.jersey2.store

## Purpose
HTTP client-side stores that implement the core store interfaces by calling a remote DragonRider REST API through a Jersey 2 client.

## Contents
- `RelicVaultHttp.java` - extends `AbstractRelicVault`; remote feature store (`read`, `create`, `update`, `delete`, `enable`/`disable`, `readAll`, group methods such as `addToGroup`, `enableGroup`, `readGroup`, `readAllGroups`, role grants, `clear`, `createSchema`). Constructors take `rootApiUrl` plus optional `apiKey` or `username`/`password`; `getUrl`/`setUrl`.
- `PropertyStoreHttp.java` - extends `AbstractPropertyStore`; remote property store (`createProperty`, `readProperty`, `readAllProperties`, `deleteProperty`, `existProperty`, `listPropertyNames`, `clear`). Same constructors and auth helpers (`buildAuthorization4ApiKey`, `buildAuthorization4UserName`).

## Notes for agents
- Both classes expose a Jersey client via `getJerseyClient()`.
- Typical wiring is as the `dragon-rider.store` bean (see `src/test/resources/spring-context.xml`).
