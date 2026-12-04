<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md – org.dragonrider.security (main)

## Purpose
Production package of the Spring Security integration for dragon-rider. Bridges Spring Security's `SecurityContextHolder` to dragon-rider's authorization API.

## Contents
- `SpringSecurityAuthorisationManager.java` – extends `AbstractAuthorizationManager` (from dragon-rider-core). Implements `getCurrentUserPermissions()` (granted authorities of the current `Authentication` as a `Set<String>`, empty for anonymous), `listAllPermissions()` (same as current user permissions) and `getCurrentUserName()` (`auth.getName()` or `"anonymous"`).
- `package-info.java` – package Javadoc only.

## Notes for agents
- Anonymous is detected via `instanceof AnonymousAuthenticationToken`; a null `Authentication` would cause an NPE.
- Permissions are role names such as `ROLE_USER`, matched against `<role name="..."/>` in feature `<security>` blocks.
