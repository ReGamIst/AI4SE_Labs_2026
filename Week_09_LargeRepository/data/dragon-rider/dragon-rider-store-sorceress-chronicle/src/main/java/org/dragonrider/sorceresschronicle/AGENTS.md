<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.sorceresschronicle

## Purpose
Core support code for the Cassandra store: connection management, constants (table/column names), CQL generation and row-to-domain mapping.

## Contents
- `SorceressChronicleConnection.java` — wraps DataStax `Cluster`/`Session`. Constructors for default (127.0.0.1:9042), user/password, host/port(/credentials) or an existing `Cluster`. Methods: `initSession()`, `createKeySpace()` / `createKeySpace(name, rf)`, `dropSchema()`, `isColumnFamilyExist(name)`, `close()`, getters/setters. `getSession()`/`getCluster()` lazily call `initSession()`.
- `SorceressChronicleConstants.java` — ports, defaults (keyspace `dragonrider`, replication factor 3), table names `audit`/`features`/`properties`, `COL_EVENT_*`, `COL_FEAT_*`, `COL_PROPERTY_*` column names, `CQL_CREATEKEYSPACE`. Private constructor.
- `SorceressChronicleQueryBuilder.java` — builds CQL strings (`cqlCreateColumnFamily*`, `cqlCreateFeature`, `cqlCreateEvent(ttl)`, group/role queries, drop/truncate, audit search with `IN` filters) from a connection's keyspace.
- `SorceressChronicleMapper.java` — static `mapFeature`, `mapFeaturePermissions`, `mapProperty`, `mapEvent` converting driver `Row` to `Feature`/`Property`/`Event`.

## Subfolders
- `store/` — RelicVault, PropertyStore and EventRepository implementations.

## Notes for agents
- Columns are stored as: feature enable as int 0/1, strategy as JSON string, custom properties as `map<varchar,varchar>` of JSON, roles as `set<varchar>`.
- Audit search CQL concatenates values into the string (not parameterized) and uses `ALLOW FILTERING`.
- The `*HitCount` builder methods mutate the passed `EventQueryDefinition` (add the check-OK action filter).
- `SDF_TIMESTAMP` is a shared static `SimpleDateFormat` (not thread-safe).
- `SorceressChronicleConstants.KEYSPACE` ("DRAGONRIDER") differs from `DEFAULT_KEYSPACE` ("dragonrider").
