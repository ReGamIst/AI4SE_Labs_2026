<!-- Created by Claude Code (claude-sonnet-5-5) -->
# resources

## Purpose
JAX-RS resource classes (annotated with `@Path` and Swagger `@Api`) exposing Dragon Rider administration, store, property and monitoring operations over REST.

## Contents
- `AbstractResource` – base class of all resources.
- `DragonRiderResource` – `/dragonrider`: status, security, and `check/{uid}` (GET and POST).
- `RelicVaultResource` – `/dragonrider/store`: features, groups, clear, create schema, cache (GET/POST).
- `FeatureResource` – `/dragonrider/store/features/{uid}`: GET/PUT/DELETE plus POST enable, disable, grantrole/{role}, removerole/{role}, addgroup/{groupName}, removegroup/{groupName}.
- `GroupResource` – `/dragonrider/store/groups/{groupName}`: GET, POST enable/disable.
- `PropertyStoreResource` – `/dragonrider/propertyStore`: properties, clear, create schema, cache.
- `PropertyResource` – `/dragonrider/propertyStore/properties/{name}`: GET/PUT/DELETE, POST update.
- `MonitoringResource` – `/dragonrider/monitoring` and `/{uid}`.
- `RuntimeExceptionMapper` – `ExceptionMapper<RuntimeException>` for error responses.
- `package-info.java` – package documentation.

## Subfolders
- `domain/` – API beans (DTOs) used by these resources.

## Notes for agents
- Operation and resource path segments come from constants (e.g. `OPERATION_ENABLE`, `RESOURCE_FEATURES`, `STORE_CLEAR`) rather than literals.
