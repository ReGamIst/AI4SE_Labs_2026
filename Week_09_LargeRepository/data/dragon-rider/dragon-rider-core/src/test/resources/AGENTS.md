<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/test/resources

## Purpose
Fixtures for tests: XML configs, SQL scripts and logging/Spring config.

## Contents
- `dragon-rider.xml`, `dragon-rider-parser-{all,features,properties}.xml` — general configs.
- `test-feature-ko1..7.xml`, `test-featureXmlParserTest-*.xml` — valid/invalid feature XML for parser tests.
- `test-property1..5.xml` — property XML; `test-*Strategy*.xml`, `test-strategy-officehour.xml`, `test-expressionFlipStategy-ok.xml` — strategy fixtures.
- `ff-store.sql`, `ff-invalidstore.sql`, `schemanamed-ff-store.sql`, `named-schema-ddl.sql`, `ddl-prefix-schema.sql`, `ddl-prefix-data.sql` — SQL for JDBC store tests (plain, invalid data, named schema, table prefix).
- `applicationContext.xml` — Spring context; `logback.xml` — logging.

## Subfolders
None.
