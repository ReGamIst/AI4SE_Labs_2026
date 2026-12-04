<!-- Created by Claude Code (claude-sonnet-5-5) -->
# rowmapper

## Purpose
Spring JDBC `RowMapper` implementations converting result-set rows into dragon-rider domain objects.

## Contents
- `FeatureRowMapper.java` - maps a feature row to `Feature` (used by `TreasuryLedger`).
- `CustomPropertyRowMapper.java` - maps a property row to `Property<?>` (used by `TreasuryLedger` and `CustodyLedger`).
- `RoleRowMapper.java` - maps role/permission rows.
- `EventRowMapper.java` - maps an audit row to `Event` (used by `AuditLedger`).
- `HitCountRowMapper.java` - maps aggregate rows to `HitCountDto`.
- `package-info.java` - package doc.
