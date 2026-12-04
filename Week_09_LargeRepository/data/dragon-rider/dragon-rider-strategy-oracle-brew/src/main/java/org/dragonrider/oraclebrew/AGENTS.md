<!-- Created by Claude Code (claude-sonnet-5-5) -->
# oraclebrew (main package)

## Purpose
Implements a DragonRider `ToggleDoctrine` that delegates feature-toggle evaluation to a Drools-based rule engine ("OracleBrew"; `org.kie.*` APIs).

## Contents
- `DragonRiderOracleBrewToggleDoctrine.java` — extends `RevolvingDoctrine`. Constructors `(String baseName)` or `(Set<String> ruleFiles)`; `init(featureName, initParam)` for XML config with keys `basename` or `ruleFiles` (comma-separated). `evaluate(uid, store, ctx)` wraps args in a request and calls the service.
- `DragonRiderOracleBrewService.java` — singleton holding the `KieSession`. `initFromBaseName(name)` (classpath kmodule.xml), `initFromRulesFiles(Set)` (KieHelper, STREAM mode, pseudo clock), `isInitialized()`, `getInstance()`, `evaluate(request)`.
- `DragonRiderOracleBrewRequest.java` — fact bean (featureName, relicVault, executionContext, `toggled`, `evaluated`) inserted into the session; rules modify it.
- `package-info.java` — package documentation.

## Notes for agents
- The session is initialised once per JVM; the doctrine skips init if already initialised, while calling the service init twice throws `IllegalStateException`.
- `evaluate` sets global `store` to the request's RelicVault, inserts the request, fires all rules, deletes the fact, and returns `toggled` (default false).
- Rules should set `evaluated=true` to avoid re-firing. DRL files are loaded via the system classloader.
