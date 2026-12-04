<!-- Created by Claude Code (claude-sonnet-5-5) -->
# META-INF

## Purpose
Spring auto-discovery metadata for the module.

## Contents
- `spring.factories` - registers `org.springframework.cloud.bootstrap.BootstrapConfiguration` pointing to `DragonRiderBootstrapConfiguration`.

## Notes for agents
- The registered class name is `org.dragon-rider.spring.sky-charter.source.DragonRiderBootstrapConfiguration` (hyphens), which does not match the real package `org.dragonrider.spring.skycharter.source`, so the bootstrap configuration will likely not load until fixed.
