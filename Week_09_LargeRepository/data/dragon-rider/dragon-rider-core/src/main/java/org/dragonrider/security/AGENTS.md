<!-- Created by Claude Code (claude-sonnet-5-5) -->
# security

## Purpose
Pluggable authorization: lets features be restricted to user permissions.

## Contents
- `AuthorizationsManager.java` — interface: `getCurrentUserName`, `getCurrentUserPermissions`, `listAllPermissions`, `toJson`.
- `AbstractAuthorizationManager.java` — base implementation.
- `package-info.java` — package doc.

## Subfolders
None.

## Notes for agents
- Set on `DragonRider` via `setAuthorizationsManager`.
