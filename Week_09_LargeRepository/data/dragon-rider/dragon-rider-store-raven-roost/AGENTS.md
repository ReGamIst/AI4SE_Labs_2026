<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-raven-roost

## Purpose
Maven module (`org.dragon-rider:dragon-rider-store-raven-roost`, jar, parent `dragon-rider-parent` 1.8.3) providing feature, property and event stores plus a cache provider backed by Ehcache 2.10.6, with Terracotta support for clustering.

## Contents
- `pom.xml` - depends on `dragon-rider-core`, `dragon-rider-utils-json` and `net.sf.ehcache:ehcache`; the Terracotta toolkit is test-scoped. License resolver points at `../src/license`.
- `.gitignore` - ignore rules.

## Subfolders
- `src/` - main and test sources.

## Notes for agents
- Java package root is `org.dragonrider` (`cache`, `ravenroost`, `store`).
