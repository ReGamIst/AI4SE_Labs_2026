<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/noalterbean

## Purpose
Tests `@Flip` with no alternative bean/class (feature on/off only).

## Contents
- `SampleService.java` - interface with `@Flip(name = "AwesomeFeature")` on a method.
- `SampleServiceFeature.java` - implementation, `@Component("dragonrider.runeward.noalterbean")`.
- `SampleServiceFeatureTest.java` - Spring JUnit4 test.

## Notes for agents
- With the feature disabled and no alter target, the advisor returns `null` instead of calling the method.
