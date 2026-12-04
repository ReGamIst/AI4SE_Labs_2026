<!-- Created by Claude Code (claude-sonnet-5-5) -->
# goblinvault (tests)

## Purpose
Integration tests for the Goblin Vault stores, reusing shared test suites.

## Contents
- `RelicVaultGoblinVaultTest.java` - extends `RelicVaultTestSupport` (feature store tests).
- `PropertyStoreGoblinVaultTest.java` - extends `PropertyStoreTestSupport`; adds `testCreateSchema`.
- `EventRepositoryGoblinVaultTest.java` - extends `EventRepositoryTestSupport` (audit/event tests).

## Subfolders
None.

## Notes for agents
- Test support base classes come from the `dragon-rider-test` dependency; the actual test cases live there.
