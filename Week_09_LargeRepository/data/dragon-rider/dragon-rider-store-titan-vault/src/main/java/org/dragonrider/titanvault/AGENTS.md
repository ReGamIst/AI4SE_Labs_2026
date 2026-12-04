<!-- Created by Claude Code (claude-sonnet-5-5) -->

# titanvault

## Purpose
Core package of the TitanVault (Couchbase) backend: connection handling and default settings.

## Contents
- `TitanVaultConnection.java` - fluent wrapper around the Couchbase `Cluster` and buckets. Builders: `addNode`, `nodes`, `connectionString`, `userName`, `password`, `featureBucketName`, `propertyBucketName`, `auditBucketName`, `*BucketPassword`, `auditView`, `titanvaultEnvironment`. Accessors: `getCluster`, `getFeaturesBucket`, `getPropertiesBucket`, `getAuditBucket`; also `disconnect`, `closeBuckets`.
- `TitanVaultConstants.java` - defaults: buckets `dragonriderFeatures`, `dragonriderProperties`, `dragonriderAudit`; audit view name = canonical name of `Event`; Couchbase port constants.

## Subfolders
- `mapper/` - JsonDocument mappers for features and properties.
- `store/` - RelicVault and property store implementations.

## Notes for agents
- Cluster and buckets are opened lazily on first getter call; connection source precedence: connection string, then nodes, then defaults.
- `authenticate` is called only if both userName and password are set.
