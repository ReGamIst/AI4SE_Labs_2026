<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/test/resources

## Purpose
Spring and feature configuration for tests.

## Contents
- `applicationContext-dragon-rider-citadel-watch-test.xml` — Spring context: `MBeanExporter` (autodetect, annotation-based assembler and naming strategy), a `dragon-rider` bean (`DragonRider` built from `test-dragon-rider-citadel-watch.xml`, `autocreate=false`), and component scan.
- `test-dragon-rider-citadel-watch.xml` — features file: `citadel-watchEnabledFeature` (on), `citadel-watchDisabledFeature` (off), `citadel-watchFeatureWithAuth` (off, roles ROLE_USER, ROLE_ADMIN).

## Notes for agents
- The XML uses `org.dragon-rider.*` names for the bean class and scan package, unlike the Java package `org.dragonrider`.
