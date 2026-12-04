<!-- Created by Claude Code (claude-sonnet-5-5) -->
# cache

Test support for cache managers.

## Contents
- `AbstractCacheManagerJUnitTest.java` — abstract JUnit base; subclasses implement `getCacheManager()` (a `DRAGONRIDERCacheManager`). Tests: put, put several, no duplicates, evict, evict missing feature, clear.
- `package-info.java` — package docs.
