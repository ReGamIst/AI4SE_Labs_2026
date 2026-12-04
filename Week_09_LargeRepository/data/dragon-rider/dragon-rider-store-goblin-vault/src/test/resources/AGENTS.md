<!-- Created by Claude Code (claude-sonnet-5-5) -->
# resources

## Purpose
Test configuration files used when running the store tests.

## Contents
- `dragon-rider.xml` - sample dragon-rider XML config (schema 1.4.0) defining features (`AwesomeFeature`, `first` with custom properties, groups `GRP0`/`GRP1` with an `ExpressionFlipStrategy`) and properties `a` to `g`.
- `goblin-vault-site.xml` - HBase-style site config: `goblin-vault.cluster.distributed=false`, `goblin-vault.zookeeper.quorum=192.168.80.166`, `goblin-vault.zookeeper.property.clientPort=2181`.

## Subfolders
None.

## Notes for agents
- Tests need a reachable HBase/ZooKeeper at the configured quorum (hard-coded IP).
- Key names here use `goblin-vault.` (hyphen) whereas `GoblinVaultConstants` uses `goblinvault.`.
