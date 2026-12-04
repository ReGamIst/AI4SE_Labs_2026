<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/noannotation

## Purpose
Tests flipping when beans are declared in XML only (no `@Component`/`@Service`).

## Contents
- `GreetingService2.java` - interface with `@Flip` on methods (`language-french` -> bean `greeting.noannotation.french` or class `GreetingServiceFrenchImpl2`; `language-german` -> `GreetingServiceGermanImpl`).
- `GreetingServiceEnglishImpl2.java`, `GreetingServiceFrenchImpl2.java`, `GreetingServiceGermanImpl.java` - implementations.
- `RuneWardWithoutAnnotationTest.java` - test using `classpath:applicationContext-no-annotation.xml`.

## Notes for agents
- Exercises the fallback in `FeatureAdvisor.getExecutedBeanName` that scans bean definitions.
