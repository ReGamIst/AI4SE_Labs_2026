<!-- Created by Claude Code (claude-sonnet-5-5) -->
# audit/proxy

## Purpose
Decorators that wrap the real stores and publish audit events for each operation.

## Contents
- `RelicVaultAuditProxy.java` — implements `RelicVault` (feature store), delegates and emits events.
- `PropertyStoreAuditProxy.java` — implements `PropertyStore`, same for properties.
- `package-info.java` — package doc.

## Subfolders
None.

## Notes for agents
- `DragonRider.audit()` / `setEnableAudit` turns these proxies on; `getConcreteRelicVault()` / `getConcretePropertyStore()` return the unwrapped stores.
