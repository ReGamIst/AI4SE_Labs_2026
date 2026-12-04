<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/test/resources

## Purpose
Test classpath resources.

## Contents
- `dragon-rider-phoenix-vault.properties` — sample config: feature table `dragon-rider-features-table` and property table `dragon-rider-properties-table`, both PROVISIONED with rcu=10, wcu=8 (keys `dragon-rider.store.phoenix-vault.{feature|property}.table.*`).

## Notes for agents
- File name and key prefix (hyphenated) differ from what `PhoenixVaultConstants` reads (`dragonrider-phoenixvault.properties`, `dragonrider.store.phoenixvault...`), so it is likely not picked up by the code as written.
