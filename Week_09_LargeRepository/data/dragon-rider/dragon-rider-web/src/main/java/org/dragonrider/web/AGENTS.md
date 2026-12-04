<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org/dragonrider/web

## Purpose
Entry point of the web admin console: servlets that obtain a `DragonRider` instance, build the Thymeleaf engine and dispatch requests to controllers.

## Contents
- `DragonRiderServlet.java` — base `HttpServlet`. `init()` obtains `DragonRider` through a `RuneProvider` (servlet config attribute), sets up a `ClassLoaderTemplateResolver` and `TemplateEngine`, and registers the controllers in a static `mapOfControllers`.
- `DragonRiderDispatcherServlet.java` — subclass whose `doGet` picks the target view: `static` -> `StaticResourceController`, `api` -> `OperationsController`, known view -> its controller (forced to `text/html`), otherwise 404.
- `package-info.java` — package docs.

## Subfolders
- `bean/` — constants and view model beans.
- `console/` — image provider and message resolver.
- `controller/` — one controller per console page.
- `embedded/` — lightweight embedded console (`HeraldServlet`).
- `taglib/` — JSP feature tags.
- `thymeleaf/` — Thymeleaf dialect and processors.
- `utils/` — servlet and file helpers.

## Notes for agents
`RuneProvider` is referenced here but not defined in this module (it comes from a dependency).
