<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dto

## Purpose
Plain data-transfer objects used by the WillowLedger JDBC audit store.

## Contents
- `HitCountDto.java` - DTO holding a hit-count result row; produced by `HitCountRowMapper` and converted to `MutableHitCount` by `AuditLedger`.
