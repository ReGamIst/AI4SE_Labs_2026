<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org/dragonrider/web/utils

## Purpose
Small static helpers for the web module.

## Contents
- `WebUtils.java` — servlet helpers: `getCookie(request, name)`, `getSessionId`, `getSessionAttribute`, `setSessionAttribute` (null value removes the attribute). Uses `Util.assertNotNull`.
- `FileUtils.java` — file/resource helper utilities.
