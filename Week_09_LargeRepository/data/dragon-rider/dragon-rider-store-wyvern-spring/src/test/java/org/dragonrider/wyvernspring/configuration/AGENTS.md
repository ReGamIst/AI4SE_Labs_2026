<!-- Created by Claude Code (claude-sonnet-5-5) -->
# configuration (tests)

Purpose: Spring configuration for tests.

## Contents
- `ESConfigurationTest.java` - `@Configuration` with `ElasticsearchOperations` and a `TransportClient` bean built from `elasticsearch.host` and `elasticsearch.ports` (`;`-separated) in `es.properties`.
