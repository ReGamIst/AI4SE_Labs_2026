<!-- Created by Claude Code (claude-sonnet-5-5) -->
# ansi

## Purpose
ANSI escape-sequence helpers for coloured terminal output used by the herald-hall CLI.

## Contents
- `AnsiTerminal.java` — static utility: `setup(fg, bg, attr)`, `foreGroundColor`, `textAttribute`, `print(text[, os|color])`, colour shortcuts `white/yellow/red/cyan/green`, and timestamped loggers `logInfo/logWarn/logError` (`yyyy-MM-dd HH:mm:ss [LEVEL]`). Implements `AnsiConstants`.
- `AnsiConstants.java` — escape constants `PREFIX` (`\033[`), `SEPARATOR` (`;`), `POSTFIX` (`m`).
- `AnsiForegroundColor.java`, `AnsiBackGroundColor.java` — enums of colour codes (`getCode()`).
- `AnsiTextAttribute.java` — enum: CLEAR(0), BOLD(1), LIGHT(1), DARK(2), UNDERLINE(4), REVERSE(7), HIDDEN(8).
- `package-info.java` — package doc.

## Notes for agents
- `print` routes through jansi `AnsiConsole.out` on WINDOWS, plain `System.out` on UNIX/OS_X/SOLARIS (or when the OS is unknown/null). The OS comes from `util.OSUtil`.
- The log methods print the `[LEVEL]` tag via colour helpers but finish with `System.out.println`.
