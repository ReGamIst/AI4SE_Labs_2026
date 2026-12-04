<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - src/test/resources

## Purpose
Spring/XML configuration used by tests.

## Contents
- `dragon-rider.xml` - DragonRider test configuration.
- `spring-context.xml` - beans `dragon-rider` (`DragonRider`) and `dragon-rider.store` (`RelicVaultHttp`, a remote store).
- `test-WebApi-context.xml` - beans `dragon-rider`, `dragon-rider.store` (`InMemoryRelicVault`) and `dragon-rider.webapi.store` (`RelicVaultResource`) for server-side tests.
