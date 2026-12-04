<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org/dragonrider/web/controller

## Purpose
One controller per page of the full admin console. Each renders a Thymeleaf view from `src/main/resources/views`.

## Contents
- `AdminConsoleController.java` — interface: `process(req, res)` and `getTemplateFile()`.
- `AbstractController.java` — base class holding the `DragonRider` instance and `TemplateEngine`; exposes `get(req, res)` (also used with a 3-arg form for static/API).
- Page controllers: `HomeController`, `InfosController`, `FeaturesController`, `PropertiesController`, `SettingsController`, `AuditController`, `FeatureUsageController`, `TimeSeriesController`, `NotFoundController` (404).
- `StaticResourceController.java` — serves files from `static/` with content types from `WebConstants`.
- `OperationsController.java` — handles the `api` view: console actions and JSON/file operations.

## Notes for agents
Controllers are constructed as `new XController(dragonrider, templateEngine)` and registered by `DragonRiderServlet.init()` in a path-to-controller map; unknown paths fall to the 404 view. To add a page, create a controller, a `view-*.html` and register it there.
