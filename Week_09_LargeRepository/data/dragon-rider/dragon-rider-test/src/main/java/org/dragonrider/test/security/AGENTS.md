<!-- Created by Claude Code (claude-sonnet-5-5) -->
# security

Test-friendly authorization implementation.

## Contents
- `DefaultAuthorisationManager.java` — implements `AuthorizationsManager` with in-memory permission sets. Constructors take (user perms, all perms, optional user name); methods `getCurrentUserName`, `get/setCurrentUserPermissions`, `listAllPermissions`, `setAllPermissions`, `toJson`.
- `package-info.java` — package docs.
