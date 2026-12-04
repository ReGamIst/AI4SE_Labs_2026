<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org/dragonrider/web/thymeleaf

## Purpose
Thymeleaf integration: a custom dialect to show or hide markup by feature state, and a message resolver for the console i18n.

## Contents
- `DRAGONRIDERDialect.java` — `AbstractDialect` subclass constructed with a dialect name.
- `DragonRiderEnableAttrProcessor.java` — conditional-visibility processor: shows the element when a feature is enabled.
- `DragonRiderDisableAttrProcessor.java` — the inverse: shows it when the feature is disabled.
- `CustomMessageResolver.java` — `IMessageResolver` used by the template engine in `DragonRiderServlet` to resolve `dragon-rider-messages*.properties`.

## Notes for agents
Both processors extend `AbstractStandardConditionalVisibilityTagProcessor`. A similarly named resolver exists in `org.dragonrider.web.console`.
