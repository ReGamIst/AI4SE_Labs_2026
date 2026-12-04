<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (tests)

## Purpose
JUnit tests for the EmberForge-backed stores. They plug the EmberForge classes into shared test suites.

## Contents
- `RelicVaultEmberForgeTest.java` - extends `RelicVaultTestSupport`; runs the shared feature-store tests against `RelicVaultEmberForge`.
- `PropertyStoreEmberForgeTest.java` - extends `PropertyStoreTestSupport`; runs the shared property-store tests against `PropertyStoreEmberForge`.

## Notes for agents
- The test assertions live in the support classes from the `dragon-rider-test` module (test-scoped dependency), not here. The data they load is `src/test/resources/dragon-rider.xml`.
