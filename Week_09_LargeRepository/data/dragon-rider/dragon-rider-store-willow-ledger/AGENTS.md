<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-willow-ledger

## Purpose
Maven module (`jar`, parent `dragon-rider-parent` 1.8.3) providing JDBC/RDBMS-backed stores for dragon-rider: features, properties and audit events.

## Contents
- `pom.xml` - depends on `dragon-rider-core`, `spring-jdbc`, `spring-context`; tests use `dragon-rider-test` and JUnit. Sets `license.licenseResolver`.

## Subfolders
- `src/` - main sources (`TreasuryLedger`, `CustodyLedger`, `AuditLedger`) and tests.

## Notes for agents
- Naming: TreasuryLedger = feature store, CustodyLedger = property store, AuditLedger = event repository.
