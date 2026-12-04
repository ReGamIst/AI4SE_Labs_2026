<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store

## Purpose
Spring Cloud Config-backed storage classes for DragonRider: a read-only property store and a (stub) config-server environment repository.

## Contents
- `DragonRiderPropertyStoreSpringConfig.java` - extends `AbstractPropertyStore`; wraps a Spring `PropertySource<Property<?>>`. Implements `existProperty`, `readProperty`, `readAllProperties`, `listPropertyNames`.
- `DragonRiderEnvironmentRepository.java` - implements Spring Cloud Config Server `EnvironmentRepository`; `findOne(application, profile, label)` is an unimplemented TODO stub returning `null`.

## Notes for agents
- The store is read-only: `clear()`, `createProperty()` and `deleteProperty()` throw `UnsupportedOperationException`.
- `listPropertyNames()` checks `propertySource.getClass().isAssignableFrom(EnumerablePropertySource.class)`, which is only true when the class is exactly `EnumerablePropertySource`; for subclasses (e.g. `DragonRiderPropertySource`) it falls through and returns an empty set. Likely a bug (the check is inverted).
