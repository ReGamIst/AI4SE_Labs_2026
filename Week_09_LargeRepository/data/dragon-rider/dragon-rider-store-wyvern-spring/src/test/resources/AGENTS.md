<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test resources

Purpose: fixtures for the tests.

## Contents
- `dragon-rider.xml` - sample feature config: `AwesomeFeature`, `first`, groups `GRP0` (`second`) and `GRP1` (`forth` with an ExpressionFlipStrategy `third | second`, and `third`), with security roles.
- `es.properties` - `elasticsearch.host=localhost`, `elasticsearch.ports=9200;9201;9202`, read by `ESConfigurationTest`.
