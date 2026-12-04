<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.phoenixvault.feature (test)

## Purpose
Integration test of the DynamoDB feature store.

## Contents
- `RelicVaultPhoenixVaultIT` — extends `RelicVaultTestSupport` (from `dragon-rider-test`); runs with `LocalstackDockerTestRunner`, `@BeforeClass`/`@AfterClass` set up and tear down the store, plus its own `@Test` cases.

## Notes for agents
- Requires Docker (LocalStack). Same package as the store, so it can call package-private `clearData()`.
