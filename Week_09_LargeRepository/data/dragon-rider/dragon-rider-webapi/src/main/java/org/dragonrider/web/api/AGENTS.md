<!-- Created by Claude Code (claude-sonnet-5-5) -->
# web.api

## Purpose
Root package of the Dragon Rider REST API: JSON and Swagger configuration, with resources and security in subpackages.

## Contents
- `DragonRiderJacksonMapper` – extends core `DragonRiderCustomObjectMapper`; JAX-RS `ContextResolver<ObjectMapper>` supplying the Jackson mapper.
- `DragonRiderSwaggerConfiguration` – final class holding Swagger configuration.
- `package-info.java` – package documentation.

## Subfolders
- `resources/` – JAX-RS resources (REST endpoints) and exception mapper.
- `security/` – security context implementation and holder.
