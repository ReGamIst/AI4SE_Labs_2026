<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org/dragonrider/web/taglib

## Purpose
JSP tags that render their body depending on a feature's state.

## Contents
- `AbstractFeatureTag.java` — base `TagSupport` with the `featureid`, `shareHttpSession`, `var`, `scope` attributes.
- `FeatureTagEnable.java` — renders the body when the feature is enabled (JSP tag `enable`).
- `FeatureTagDisable.java` — renders the body when the feature is disabled (JSP tag `disable`).
- `package-info.java` — package docs.

## Notes for agents
Tag registration is in `src/main/resources/META-INF/tags/dragon-rider.tld`. Tested by `FeatureTagEnableTest`.
