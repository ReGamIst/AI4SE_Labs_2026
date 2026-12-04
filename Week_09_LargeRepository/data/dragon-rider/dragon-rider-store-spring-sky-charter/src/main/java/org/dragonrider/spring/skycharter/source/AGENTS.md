<!-- Created by Claude Code (claude-sonnet-5-5) -->
# source

## Purpose
Exposes DragonRider properties as a Spring Cloud bootstrap `PropertySource`, so Spring applications can read DragonRider-stored properties.

## Contents
- `DragonRiderBootstrapConfiguration.java` - `@Configuration` with nested `DragonRiderPropertySourceConfiguration` (conditional on `spring.cloud.custom.config.enabled`, true if missing); takes a `DragonRider` bean and declares the `DragonRiderPropertySourceLocator` bean. Constructor prints the DragonRider instance to stdout.
- `DragonRiderPropertySourceLocator.java` - implements `PropertySourceLocator`; `locate(Environment)` returns a new `DragonRiderPropertySource`.
- `DragonRiderPropertySource.java` - `EnumerablePropertySource` named `DRAGONRIDERSource`; `getPropertyNames()` and `getProperty(name)` delegate to `dragonrider.getPropertiesStore()` (returns the `Property` object, or null if absent).
- `package-info.java` - package javadoc.

## Notes for agents
- `getProperty` returns the `Property<?>` object itself, not its raw value.
