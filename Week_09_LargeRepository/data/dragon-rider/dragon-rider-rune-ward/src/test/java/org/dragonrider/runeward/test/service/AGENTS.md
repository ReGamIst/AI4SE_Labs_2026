<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/service

## Purpose
Tests flipping on stereotype-annotated beans (`@Service`, `@Repository`) where `@Flip` sits on the interface type.

## Contents
- `FlippingServiceStereotype.java` - interface, `@Flip(name="language-french", alterBean="whole.french.service")`; methods `hello1()`, `hello2()`.
- `FlippingServiceEnglish.java` / `FlippingServiceFrench.java` - `@Service("whole.english.service")` / `@Service("whole.french.service")`.
- `FlippingRepositoryStereotype.java` - interface, `@Flip(name="language-french", alterBean="whole.french.repo")`.
- `FlippingRepositoryEnglish.java` / `FlippingRepositoryFrench.java` - `@Repository("whole.english.repo")` / `@Repository("whole.french.repo")`.
- `FlippingServiceTest.java`, `FlippingRepositoryTest.java` - Spring JUnit4 tests; they enable/disable `language-french` on `DragonRider`.
- `package-info.java` - package docs.
