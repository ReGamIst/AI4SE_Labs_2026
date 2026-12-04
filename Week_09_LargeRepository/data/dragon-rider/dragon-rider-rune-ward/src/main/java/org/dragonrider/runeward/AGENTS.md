<!-- Created by Claude Code (claude-sonnet-5-5) -->
# runeward package (org.dragonrider.runeward)

## Purpose
Core of the "rune ward" module: the `@Flip` annotation and the Spring AOP machinery that routes a method call to an alternative implementation when a feature is toggled.

## Contents
- `Flip.java` - runtime annotation (METHOD/TYPE, `@Inherited`). Attributes: `name` (feature id, required), `alterBean` (bean name), `alterClazz` (class), `toggledoctrine` (override strategy class), `flippingInitParams` (JSON init params), `contextLocation`.
- `ContextLocation.java` - enum NONE / PARAMETER / DRAGONRIDER: where the `ToggleContext` comes from (first `ToggleContext` method parameter, or `DragonRider.getCurrentContext()`).
- `FeatureAdvisor.java` - AOP Alliance `MethodInterceptor` (`@Component("ff.advisor")`). `invoke()` finds `@Flip`, calls `check()`, then `invokeAlterBean()` or `invokeAlterClazz()`, else `mi.proceed()`.
- `FeatureAutoProxy.java` - `AbstractAutoProxyCreator` (`@Component("ff.autoproxy")`) that proxies beans implementing an interface that has `@Flip` on the type or on a declared method; uses `ff.advisor` as interceptor.
- `package-info.java` - package docs.

## Notes for agents
- `@Flip` lookup order in the advisor: method, declaring interface, then implementation class.
- If the feature is OFF and neither `alterBean` nor `alterClazz` is set, the call returns `null` (skipped, not proceeded).
- If the feature is ON with no alternative (or the alternative equals the current bean/class), the original method runs.
- Only beans with at least one non-`java.` interface carrying `@Flip` are proxied; static methods are rejected (IllegalArgumentException).
- Exceptions from the alter target are unwrapped unless `DragonRider.isAlterBeanThrowInvocationTargetException()` is true.
- `getExecutedBeanName` reads the `@Component/@Service/@Repository` value, else scans the context's bean definitions.
