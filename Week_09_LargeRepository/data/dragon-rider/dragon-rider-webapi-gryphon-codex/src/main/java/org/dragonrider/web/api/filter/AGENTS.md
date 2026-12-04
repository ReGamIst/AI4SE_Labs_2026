<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - org.dragonrider.web.api.filter

## Purpose
API-key validation filter and Jersey event listeners for the DragonRider web API.

## Contents
- `ApiKey.java` - bean with `userId`, `value`, `expirationTime`.
- `ApiKeyValidatorFilter.java` - `ContainerRequestFilter` checking request keys against a static map (`getValidApiKeysMap`/`setValidApiKeysMap`); constructors with or without a key map.
- `JerseyApplicationEventListener.java` - `@Provider` `ApplicationEventListener` (`onEvent`, `onRequest`).
- `JerseyRequestEventListener.java` - `@Provider` `RequestEventListener` logging per-request events.

## Notes for agents
- The two listeners are registered in `DragonRiderApiApplicationGryphonCodex.init()`.
