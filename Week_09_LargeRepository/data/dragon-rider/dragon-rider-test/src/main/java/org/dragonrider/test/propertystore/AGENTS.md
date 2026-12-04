<!-- Created by Claude Code (claude-sonnet-5-5) -->
# propertystore

Test support for `PropertyStore` implementations.

## Contents
- `PropertyStoreTestSupport.java` — abstract JUnit base; subclasses implement `initPropertyStore()`. Contract tests for exist/add/read/update/delete/list/readAll/clear properties, including null/empty/invalid cases. Uses an `InMemoryRelicVault` as default store.
- `package-info.java` — package docs.
