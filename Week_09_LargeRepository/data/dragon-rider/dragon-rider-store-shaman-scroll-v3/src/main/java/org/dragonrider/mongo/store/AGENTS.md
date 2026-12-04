<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
MongoDB-backed implementations of the dragon-rider storage abstractions, using the MongoDB Java driver 3.x API (`MongoClient`, `MongoDatabase`, `MongoCollection<Document>`).

## Contents
- `RelicVaultMongo` — extends `AbstractRelicVault` (feature store): `create/read/update/delete`, `enable/disable`, `grantRoleOnFeature/removeRoleFromFeature`, `readAll`, group ops (`readGroup`, `enableGroup`, `addToGroup`, ...), `clear`, `createSchema`, `getFeaturesCollection`.
- `PropertyStoreMongo` — extends `AbstractPropertyStore`: `createProperty/readProperty/updateProperty/deleteProperty`, `readAllProperties`, `listPropertyNames`, `createSchema`, `getPropertiesCollection`.
- `EventRepositoryMongo` — extends `AbstractEventRepository`: `saveEvent`, hit counts by feature/host/user/source, usage history chart, audit trail search/purge, `getEventByUUID`.
- `package-info.java` — package javadoc.

## Notes for agents
Each class has many constructors (client, client+dbName, `MongoDatabase`, or a ready `MongoCollection`; some also take an XML conf file). Default names live in `ShamanScrollConstants`. Call `createSchema()` to create collections/indexes.
