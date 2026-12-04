<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.phoenixvault.property (test)

## Purpose
Integration test of the DynamoDB property store.

## Contents
- `PropertyStorePhoenixVaultIT` — extends `PropertyStoreTestSupport` (from `dragon-rider-test`); runs with `LocalstackDockerTestRunner`, with `@BeforeClass`/`@AfterClass` setup/teardown.

## Notes for agents
- Requires Docker (LocalStack).
