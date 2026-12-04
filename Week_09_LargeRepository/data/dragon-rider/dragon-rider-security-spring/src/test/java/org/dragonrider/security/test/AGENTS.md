<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md – org.dragonrider.security.test

## Purpose
JUnit 4 tests checking that dragon-rider feature checks honour the Spring Security context.

## Contents
- `FlipSecurityTests.java` – builds a `SecurityContextImpl` with user `user1` / `ROLE_USER`, creates `new DragonRider("test-dragonrider-security-spring.xml")`, sets `SpringSecurityAuthorisationManager`, and asserts `check("first")` is true and `check("third")` false. Restores the original context in `@After`.
- `FlipSecurityTests2.java` – similar test, run with `SpringJUnit4ClassRunner` and `@ContextConfiguration("classpath:*applicationContext-dragonrider-security.xml")`; same security setup.

## Notes for agents
- The tests reference `test-dragonrider-security-spring.xml` and `applicationContext-dragonrider-security.xml`, while the resource files in `src/test/resources` are named `test-dragon-rider-security-spring.xml` and `applicationContext-dragon-rider-security.xml` (extra hyphen). The names do not match, so the tests may fail to load their config; check before relying on them.
- The feature file expects `first` -> role `ROLE_USER`, `third` -> roles `X`, `Y`.
