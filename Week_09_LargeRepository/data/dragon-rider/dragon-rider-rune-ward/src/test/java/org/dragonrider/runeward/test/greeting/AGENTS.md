<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/greeting

## Purpose
Fixtures and test for flipping a "greeting" service between English and French.

## Contents
- `GreetingService.java` - interface with `@Flip(name = "language-french", alterBean = "greeting.french")` and `@Flip(name = "language-french", alterClazz = GreetingServiceFrenchImpl.class)` variants.
- `GreetingServiceEnglishImpl.java` - `@Component("greeting.english")`.
- `GreetingServiceFrenchImpl.java` - `@Component("greeting.french")`.
- `GreetingServiceTest.java` - Spring JUnit4 test of the flipping behaviour.
- `package-info.java` - package docs.
