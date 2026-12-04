<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - org.dragonrider.web.api.test

## Purpose
Tests for the web API module: simple unit tests, a sample application, and integration test subpackages.

## Contents
- `ApiKeyBeanTest.java` - tests the `ApiKey` bean.
- `Base64EncodingTest.java` - tests Authorization header encoding.
- `JacksonMarshallingTest.java` - tests JSON marshalling.
- `SampleDragonRiderJersey2Application.java` - unsecured `DragonRiderApiApplicationGryphonCodex` subclass used by tests.

## Subfolders
- `embedded/` - embedded Grizzly2 server tests.
- `filter/` - filter unit tests.
- `it/` - Jersey-test integration tests.
