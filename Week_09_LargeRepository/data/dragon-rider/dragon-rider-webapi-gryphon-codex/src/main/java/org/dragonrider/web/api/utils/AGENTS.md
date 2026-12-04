<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - org.dragonrider.web.api.utils

## Purpose
Helper for building Jersey HTTP clients and authenticated requests.

## Contents
- `ClientHttpUtils.java` - static helpers: `buildJerseyClient()` (registers `JacksonJsonProvider` and `DragonRiderJacksonMapper`), `createRequest(webTarget, auth, mediaType)`, `invokeGetMethod`, `invokeDeleteMethod`, `invokePostMethod`, `buildAuthorization4ApiKey(apiKey)`, `buildAuthorization4UserName(username, password)` (build Authorization header values).
