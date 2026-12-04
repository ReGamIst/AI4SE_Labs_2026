<!-- Created by Claude Code (claude-sonnet-5-5) -->
# util

## Purpose
Operating-system detection helpers used to pick the right console output path.

## Contents
- `OSUtil.java` — `getCurrentOS()` maps the lower-cased `os.name` property to an `OSSupported` value, caching it: contains "win"→WINDOWS, "mac"→OS_X, "nix"/"nux"/"aix"→UNIX, "sunos"→SOLARIS.
- `OSSupported.java` — enum WINDOWS("win"), OS_X("mac"), UNIX("unix"), SOLARIS("solaris").
- `package-info.java` — package doc.

## Notes for agents
- `getCurrentOS()` returns null for unrecognised OS names; `AnsiTerminal.print` handles null by using `System.out`.
