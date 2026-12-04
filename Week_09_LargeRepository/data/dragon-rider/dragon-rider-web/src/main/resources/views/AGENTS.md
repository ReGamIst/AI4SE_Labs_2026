<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/main/resources/views

## Purpose
Thymeleaf HTML templates for the full admin console, one per page plus shared fragments. Loaded from the classpath by the `ClassLoaderTemplateResolver` set up in `DragonRiderServlet`.

## Contents
- Pages: `view-home.html`, `view-features.html`, `view-properties.html`, `view-settings.html`, `view-infos.html`, `view-audit.html`, `view-featureUsage.html`, `view-timeSeries.html`, `view-404.html`.
- Fragments: `view-header.html`, `view-navbar.html`, `view-messages.html`.
- Modals: `view-modal-home.html`, `view-modal-features.html`, `view-modal-properties.html`.

## Notes for agents
- Each page name matches a controller in `org.dragonrider.web.controller` (view ids in `WebConstants`, e.g. `home`, `audit`, `featureUsage`, `timeSeries`, `404`).
- Text comes from `dragon-rider-messages*.properties` through the Thymeleaf `CustomMessageResolver`.
