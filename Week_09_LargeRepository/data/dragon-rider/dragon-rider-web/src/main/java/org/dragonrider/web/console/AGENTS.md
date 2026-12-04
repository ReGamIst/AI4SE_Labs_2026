<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org/dragonrider/web/console

## Purpose
Support classes for rendering the admin console.

## Contents
- `ImageProvider.java` — singleton (`getInstance()`) that loads png/jpg images, resizes them to 130x180, encodes them as base64 and caches them forever.
- `CustomMessageResolver.java` — Thymeleaf `IMessageResolver` implementation for console messages.

## Notes for agents
`org.dragonrider.web.thymeleaf` has another `CustomMessageResolver`; `DragonRiderServlet` imports the `thymeleaf` one.
