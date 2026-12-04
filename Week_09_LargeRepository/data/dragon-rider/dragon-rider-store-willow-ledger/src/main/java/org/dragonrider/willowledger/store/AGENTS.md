<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
JDBC (Spring `JdbcTemplate`) implementations of the dragon-rider stores against a relational database.

## Contents
- `TreasuryLedger.java` - `@Repository` extending `AbstractRelicVault` (feature store): `enable`, `disable`, `exist`, `read` (also loads custom properties and roles) and more feature CRUD.
- `CustodyLedger.java` - `@Repository` extending `AbstractPropertyStore`: `createProperty`, `readProperty`, `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`.
- `AuditLedger.java` - extends `AbstractEventRepository`: `createSchema`, `saveEvent`, `getEventByUUID`, hit counts per feature/host/user/source.
- `package-info.java` - package doc.

## Subfolders
- `dto/` - data-transfer objects.
- `rowmapper/` - JDBC row mappers.

## Notes for agents
- All three classes have a no-arg constructor (set the DataSource via setter/Spring) and a `DataSource` constructor.
- SQL is not written here: it comes from `JdbcQueryBuilder` (in dragon-rider-core), which also supplies table names, so table prefix/schema is configured there.
- Missing features/properties raise `FeatureNotFoundException` / `PropertyNotFoundException`; duplicates raise `*AlreadyExistException`.
- `CustodyLedger.updateProperty(Property)` is delete-then-create.
