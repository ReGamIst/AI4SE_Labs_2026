<!-- Created by Claude Code (claude-sonnet-5-5) -->
# conf

## Purpose
XML configuration parsing: reads features and properties definitions into objects and writes them back.

## Contents
- `XmlParser.java` — final utility with tag/attribute constants (`features`, `feature`, `uid`, `enable`, `feature-group`, `flipstrategy`, ...); parses and exports XML.
- `XmlConfig.java` — result holder with `getFeatures()` and `getProperties()` maps.
- `XmlParserErrorHandler.java` — SAX error handler for schema validation.
- `package-info.java` — package doc.

## Subfolders
None.

## Notes for agents
- XSDs live in `src/main/resources` (latest `dragon-rider-1.6.xsd`).
