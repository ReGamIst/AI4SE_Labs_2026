<!-- Created by Claude Code (claude-sonnet-5-5) -->
# heraldhall (tests)

## Purpose
JUnit tests for the CLI processor, parser and ANSI helpers.

## Contents
- `AbstractCommandLineTest.java` — base class that captures stdout/stderr (`init`, static `cleanUpStreams`) and offers `assertOutputContains(String...)`.
- `TestNotConnected.java` — commands before `connect`: help, list/ls, invalid word, connect with invalid env, bad credentials and valid credentials.
- `TestConnected.java` — commands after `connect` (`testCmdConnect`, plus instance tests).
- `ParserTest.java` — `testParse`, a commons-cli parsing check.
- `AnsiTerminalTest.java` — tests for `AnsiTerminal`, colours, text attributes, `OSUtil`, and a simulated main run.

## Notes for agents
- Tests rely on `dragon-rider-herald-hall-config.xml` and `dragon-rider-herald-hall-features.xml` in `src/test/resources`.
