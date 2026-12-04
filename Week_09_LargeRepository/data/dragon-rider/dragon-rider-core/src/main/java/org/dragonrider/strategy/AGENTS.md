<!-- Created by Claude Code (claude-sonnet-5-5) -->
# strategy

## Purpose
Built-in `ToggleDoctrine` implementations deciding whether a feature is on.

## Contents
- `RevolvingDoctrine.java` — abstract base implementing `ToggleDoctrine`.
- `ClientFilterStrategy.java` (param `grantedClients`) with `WhiteListStrategy.java` and `BlackListStrategy.java` subclasses.
- `ServerFilterStrategy.java` — param `grantedServers`.
- `PonderationStrategy.java` — param `weight`; `DarkLaunchStrategy.java` extends it.

## Subfolders
- `el/` — expression-based strategy.
- `time/` — office-hour and release-date strategies.

## Notes for agents
- Custom strategies extend `RevolvingDoctrine`.
