<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/goodbye

## Purpose
Fixtures for flipping with both `alterBean` and `alterClazz` on a "goodbye" service.

## Contents
- `GoodbyeService.java` - interface; methods carry `@Flip(name = "language-english", alterBean = "goodbye.english")` or `alterClazz = GoodbyeServiceEnglishImpl.class`.
- `GoodbyeServiceEnglishImpl.java` - `@Component("goodbye.english")`.
- `GoodbyeServiceFrenchImpl.java` - `@Component("goodbye.french")`.
- `package-info.java` - package docs.
