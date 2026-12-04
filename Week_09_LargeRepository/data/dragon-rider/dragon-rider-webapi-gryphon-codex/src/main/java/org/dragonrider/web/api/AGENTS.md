<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - org.dragonrider.web.api

## Purpose
Entry point for exposing the DragonRider REST API with Jersey 2 (the "GryphonCodex" flavour).

## Contents
- `DragonRiderApiApplicationGryphonCodex.java` - abstract `ResourceConfig` subclass. Inner `DragonRiderBinder` (HK2 `AbstractBinder`) binds the `DragonRider` from `getWebApiConfiguration()`. `init()` scans the package of `DragonRiderResource`, registers the event listeners, optionally Swagger (`ApiListingResource`, `SwaggerSerializers`), and the authentication/authorization filters.
- `package-info.java` - package documentation.

## Subfolders
- `filter/` - API key bean/filter and Jersey event listeners.
- `security/` - authentication and authorization filters and security-context manager.
- `utils/` - Jersey client helper (`ClientHttpUtils`).

## Notes for agents
- Subclasses must supply `getWebApiConfiguration()` (see `SampleDragonRiderJersey2Application` and `SecuredJersey2Application` in tests) and call `init()`.
- The REST resources themselves live in the `dragon-rider-webapi` dependency, not here.
