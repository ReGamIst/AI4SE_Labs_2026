<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache/it (test)

## Purpose
Integration test of the feature store combined with the Phoenix Nest cache.

## Contents
- `RelicVaultWithPhoenixNestCacheTestIT.java` – extends `RelicVaultTestSupport`; runs the shared vault tests with caching enabled.

## Notes for agents
Needs a running Phoenix Nest/Redis (started by the pom in pre-integration-test).
