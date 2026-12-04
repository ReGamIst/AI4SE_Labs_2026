<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/wholeclass

## Purpose
Tests a type-level `@Flip` that flips every method of an interface.

## Contents
- `WholeClassFlipping.java` - interface, `@Flip(name="language-french", alterBean="whole.french")`; methods `hello1()`, `hello2()`.
- `WholeClassFlippingEnglish.java` / `WholeClassFlippingFrench.java` - `@Component("whole.english")` / `@Component("whole.french")`.
- `WholeClassFlippingTest.java` - Spring JUnit4 test.
- `package-info.java` - package docs.
