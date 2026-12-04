<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - org.dragonrider.web.api.security

## Purpose
JAX-RS request filters that authenticate callers and authorize resource access against DragonRider permissions.

## Contents
- `DragonRiderAuthenticationFilter.java` - `ContainerRequestFilter` that authenticates the request; static `getApiConfig`/`setApiConfig` hold the `ApiConfig`.
- `DragonRiderAuthorizationFilter.java` - `ContainerRequestFilter` that honours `@PermitAll`, `@DenyAll` and `@RolesAllowed` (class and method level) via injected `ResourceInfo`; static `getApiConfig`/`setApiConfig`.
- `DRAGONRIDERSecurityContextAuthenticationManager.java` - extends `AbstractAuthorizationManager`; `getCurrentUserName`, `getCurrentUserPermissions`, `listAllPermissions` based on the security context.

## Notes for agents
- Both filters are registered in `DragonRiderApiApplicationGryphonCodex.init()` (conditionally on configuration); `ApiConfig` is shared through static fields.
