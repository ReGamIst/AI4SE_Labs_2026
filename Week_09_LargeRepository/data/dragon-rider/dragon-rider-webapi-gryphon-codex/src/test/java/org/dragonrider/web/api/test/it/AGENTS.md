<!-- Created by Claude Code (claude-sonnet-5-5) -->
# AGENTS.md - org.dragonrider.web.api.test.it

## Purpose
Jersey-test-framework integration tests (`*TestIT`) for the REST resources.

## Contents
- `AbstractWebResourceTestIT.java` - abstract base extending `JerseyTest`; shared setup for all ITs.
- `SecuredJersey2Application.java` - `DragonRiderApiApplicationGryphonCodex` subclass with security enabled.
- `FeatureResource2GetTestIT`, `...PostTestIT`, `...DeleteTestIT`, `...PutCreateTestIT`, `...PutUpdateAuth1TestIT`, `...PutUpdateAuth2TestIT`, `...PutUpdateGroup1TestIT`, `...PutUpdateGroup2TestIT` - single-feature resource operations (HTTP verbs, auth and group updates).
- `FeaturesResource2TestIT.java`, `GroupResourceTestIT.java`, `GroupsResourceGetTestIT.java` - features and groups collections.
- `DRAGONRIDERResource2TestIT.java`, `RelicVaultResource2TestIT.java` - top-level and vault resources.
- `SecuredDRAGONRIDERResourceTestIT.java` - behaviour with security on.

## Notes for agents
- The `TestIT` suffix suggests they run in an integration-test phase rather than plain surefire (not verified).
