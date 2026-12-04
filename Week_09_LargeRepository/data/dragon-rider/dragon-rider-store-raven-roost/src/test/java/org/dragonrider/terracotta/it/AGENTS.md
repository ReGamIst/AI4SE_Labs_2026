<!-- Created by Claude Code (claude-sonnet-5-5) -->
# it (terracotta integration tests)

## Purpose
Integration test for the store against a Terracotta cluster.

## Contents
- `RelicVaultTerracottaTestIT.java` - extends `RelicVaultTestSupport`; named `*IT` so it is an integration test rather than a unit test.

## Notes for agents
- The Terracotta toolkit is a test-scoped dependency in pom.xml; `src/test/resources/tc-config.xml` is the likely server config.
