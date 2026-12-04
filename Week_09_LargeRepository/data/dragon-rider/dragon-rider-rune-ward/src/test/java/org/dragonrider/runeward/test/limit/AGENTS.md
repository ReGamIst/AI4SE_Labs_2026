<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/limit

## Purpose
Edge-case test for invalid `@Flip` usage.

## Contents
- `InvalidParameter.java` - JUnit test with inner interface `IDoIt` (`@Flip(name = "f1") void doIt(String a)`) and two impls; the test expects `IllegalArgumentException`.
