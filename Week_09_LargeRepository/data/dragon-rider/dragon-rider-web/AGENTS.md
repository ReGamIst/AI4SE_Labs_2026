<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-web

## Purpose
Maven module providing the web layer of dragon-rider: a servlet-based admin console (Thymeleaf) to manage features and properties, a lightweight embedded console, JSP tags and a Thymeleaf dialect for conditional rendering by feature state.

## Contents
- `pom.xml` — Maven build for the module.

## Subfolders
- `src/` — Maven sources (`main` code and resources, `test`).

## Notes for agents
- Main entry points: `org.dragonrider.web.DragonRiderDispatcherServlet` (full console) and `org.dragonrider.web.embedded.HeraldServlet` (embedded console).
- Core types (`DragonRider`, `Feature`, `Property`) come from `dragon-rider-core`.
