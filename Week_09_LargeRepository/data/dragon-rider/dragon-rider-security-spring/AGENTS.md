<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md – dragon-rider-security-spring

## Purpose
Maven module (jar) that lets dragon-rider feature toggles be restricted by Spring Security roles, by supplying an `AuthorizationsManager` implementation backed by Spring's `SecurityContextHolder`.

## Contents
- `pom.xml` – artifact `dragon-rider-security-spring`, parent `org.dragon-rider:dragon-rider-parent:1.8.3`. Depends on `dragon-rider-core` (same project version), `spring-context`, `spring-security-core`, `-web`, `-config`, plus JUnit for tests.

## Subfolders
- `src/` – Maven sources: one main class (`SpringSecurityAuthorisationManager`) and two tests with test resources.

## Notes for agents
- To use it: call `dragonrider.setAuthorizationsManager(new SpringSecurityAuthorisationManager())` or wire it as the `authorizationsManager` property in Spring XML.
- The core `AbstractAuthorizationManager` and `DragonRider` classes live in the `dragon-rider-core` module, not here.
