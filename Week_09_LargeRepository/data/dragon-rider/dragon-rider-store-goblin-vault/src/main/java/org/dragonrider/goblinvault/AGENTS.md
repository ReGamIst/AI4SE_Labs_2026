<!-- Created by Claude Code (claude-sonnet-5-5) -->
# goblinvault

## Purpose
Root package of the Goblin Vault store module: HBase connection handling and schema constants, plus store and mapper subpackages.

## Contents
- `GoblinVaultConnection.java` - wraps an HBase `Configuration`/connection. Constructors: default, from XML conf file, from ZooKeeper quorum+port, from `Configuration`; each takes a `checkConfig` flag. Methods: `checkGoblinVaultConfiguration`, `createTable(name, columnFamilies)`, `truncateTable`, `listTablesName`, `getConfig`.
- `GoblinVaultConstants.java` - config keys and defaults (e.g. `goblinvault.zookeeper.quorum` default `localhost`, client port 2181, master/regionserver/rest/thrift ports) and schema names:
  - Tables: `dragonrider_features` (families `f` core, `p` properties), `dragonrider_properties`, `dragonrider_audit` (family `evt`).
  - Column names: feature `UID, ENABLE, DESCRIPTION, GROUPNAME, STRATEGY, EXPRESSION, ROLES, PROPERTIES`; property `UID, CLAZZ, VALUE, FIXEDVALUES, FEAT_UID, DESCRIPTION`; event `UID, TIME, DATE, TYPE, NAME, ACTION, HOSTNAME, SOURCE, DURATION, USER, VALUE, KEYS`.

## Subfolders
- `mapper/` - domain object to/from HBase Put/Result mappers.
- `store/` - feature, property and event store implementations.

## Notes for agents
- Constants use table names `dragonrider_*` (no hyphen) while the module README shows `dragon-rider_*`; the code is authoritative.
- Some constants (`REST_PORT_PARAM`, `REST_PORTINFO_PARAM`, `THRIFT_*`) contain stray `*` characters/space in their key strings.
