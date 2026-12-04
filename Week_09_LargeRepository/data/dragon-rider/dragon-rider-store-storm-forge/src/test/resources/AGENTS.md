<!-- Created by Claude Code (claude-sonnet-5-5) -->

# src/test/resources

## Purpose
Test resources for the StormForge store tests: feature/property definitions, logging and cluster configuration.

## Contents
- `dragon-rider.xml` – sample features (AwesomeFeature, first, second, third, forth), feature groups GRP0/GRP1, custom properties and global properties `a`–`g`, using the dragon-rider schema.
- `storm-forge-config.xml` – Hazelcast-style cluster config in the `storm-forge` namespace (group dev/dev-pass, port 5701 auto-increment, multicast join, default map/queue/ringbuffer settings).
- `logback.xml` – logback config for test output.

## Notes for agents
- Tests call `importFeaturesFromXmlFile("dragonrider.xml")` / `importPropertiesFromXmlFile("dragonrider.xml")`, but the file here is named `dragon-rider.xml` (hyphenated); check the name if loading fails.
- `storm-forge-config.xml` is only used when passed explicitly as `xmlConfigFileName` (classpath); default constructors use `new XmlConfigBuilder().build()`.
