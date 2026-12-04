<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/context

## Purpose
Test fixtures for flipping driven by a `ToggleContext` (`contextLocation`).

## Contents
- `ContextService.java` - interface with `@Flip(name = "context-french", alterBean = "context.french", ...)` on methods.
- `ContextServiceEnglishImpl.java` - `@Component("context.english")`, default implementation.
- `ContextServiceFrenchImpl.java` - `@Component("context.french")`, alternative implementation.
- `ContextStrategy.java` - `RevolvingDoctrine` whose `evaluate` is true when the context's `user.settings.language` equals "french".
- `package-info.java` - package docs.

## Notes for agents
- Used by `FeatureAdvisorTest`/`FeatureAdvisorBisTest` in the parent `runeward` test folder.
