<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-rune-ward

## Purpose
Maven module (jar) of the dragon-rider feature-toggle library that adds Spring AOP-based feature flipping: annotate an interface or method with `@Flip` and calls are routed to an alternative bean/class when a feature is on. It also provides Spring autowiring, an XML namespace and property placeholders.

## Contents
- `pom.xml` - artifact `dragon-rider-rune-ward`, parent `org.dragon-rider:dragon-rider-parent:1.8.3`. Dependencies: `dragon-rider-core`, `slf4j-api`, `spring-context`; test scope: `spring-test`, `dragon-rider-test`, `spring-aspects`. Overrides `license.licenseResolver`.
- `.gitignore` - ignore rules.

## Subfolders
- `src/` - main code (`@Flip`, advisor, auto-proxy, Spring integration) and tests.

## Notes for agents
- Entry points: `org.dragonrider.runeward.Flip`, `FeatureAdvisor`, `FeatureAutoProxy` (bean ids `ff.advisor`, `ff.autoproxy`).
- Depends on `DragonRider`, `ToggleContext`, `ToggleDoctrine` etc. from `dragon-rider-core`, not defined here.
