<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/main/resources

## Purpose
Classpath resources of the web module: console templates, i18n bundles, static assets, embedded-console files and default feature config.

## Contents
- `dragon-rider-messages.properties` plus `_de`, `_en`, `_es`, `_fr`, `_ja`, `_pt_BR` — i18n message bundles for the console (read by the `CustomMessageResolver` classes).
- `dragon-rider.xml` — XML feature config (schema `dragon-rider-1.4.0.xsd`) declaring built-in features, e.g. `dragon-rider.consoleAdmin.authenticated` (disabled by default, limits console access via the AuthorizationManager).
- `dragon-rider-template.html`, `dragon-rider-monitoring.html`, `dragon-rider-embedded.css`, `dragon-rider-embedded.js` — page template, monitoring page and assets for the embedded console (`org.dragonrider.web.embedded`).
- `jetty.xml` — Jetty server config.

## Subfolders
- `META-INF/` — JSP taglib descriptor.
- `static/` — CSS, fonts, images, JS for the full console.
- `views/` — Thymeleaf page templates for the full console.

## Notes for agents
Two UIs exist: the full Thymeleaf console (`views/` + `static/`, served by `DragonRiderServlet`/`DragonRiderDispatcherServlet`) and the lighter embedded console (`dragon-rider-embedded.*`, `HeraldServlet`).
