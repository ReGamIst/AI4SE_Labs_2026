<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/cglib

## Purpose
Runs advisor tests with CGLIB (class-based) proxies.

## Contents
- `AspectConfiguration.java` - `@Configuration @Profile("cglib") @EnableAspectJAutoProxy(proxyTargetClass = true)`.
- `Aspect.java` - test aspect class.
- `FeatureAdvisorCGLIBTest.java` - Spring JUnit4 test using `@ActiveProfiles("cglib")`.
