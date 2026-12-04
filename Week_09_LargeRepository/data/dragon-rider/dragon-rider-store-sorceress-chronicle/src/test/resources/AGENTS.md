<!-- Created by Claude Code (claude-sonnet-5-5) -->
# resources (tests)

## Purpose
Test fixtures for the module.

## Contents
- `dragon-rider.xml` — sample feature configuration (`<features>` with features, feature groups, roles and an `ExpressionFlipStrategy` on feature `forth`), schema `dragon-rider-1.2.0.xsd`.
- `sorceress-chronicle-test-queries.sql` — scratch CQL snippets (describe, insert/update/truncate features, index, audit time-range select) for manual experimentation.

## Notes for agents
- Neither file is loaded by the Java tests in this module; the SQL uses some outdated column names (`FEAT_UID`, `CUSTOM_PROPERTIES`) and is not authoritative.
