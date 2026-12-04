<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org/dragonrider/web/embedded

## Purpose
The lightweight "embedded console": a single servlet that renders and handles a small management page for features and properties, without Thymeleaf.

## Contents
- `HeraldServlet.java` — `HttpServlet`; gets `DragonRider` from the `RuneProvider` configured as a servlet init attribute; handles requests and file uploads (commons-fileupload).
- `ConsoleRenderer.java` — final utility that builds the console HTML.
- `ConsoleOperations.java` — final utility with static actions such as `createFeature(dragonrider, req)`, building `Feature` objects (description, group, strategy class via reflection) from request parameters.
- `ConsoleConstants.java` — request parameter names (e.g. `FEATID`, `DESCRIPTION`, `GROUPNAME`, `STRATEGY`).
- `package-info.java` — package docs.

## Notes for agents
Resources for this console are `dragon-rider-embedded.css/js` and `dragon-rider-template.html` in `src/main/resources`.
