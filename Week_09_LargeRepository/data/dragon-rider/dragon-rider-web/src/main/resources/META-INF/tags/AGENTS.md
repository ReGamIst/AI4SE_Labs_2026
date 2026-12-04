<!-- Created by Claude Code (claude-sonnet-5-5) -->
# src/main/resources/META-INF/tags

## Contents
- `dragon-rider.tld` — JSP tag library descriptor. URI `http://www.dragon-rider.org/taglibs/dragon-rider`, short name `dragon-rider`. Tags `enable` and `disable`, each with attributes `featureid` (required), `shareHttpSession`, `var`, `scope`.

## Notes for agents
The `tag-class` entries read `org.dragon-rider.web.taglib.FeatureTagEnable` / `FeatureTagDisable`. A hyphen is not valid in a Java package name, and the real classes are in `org.dragonrider.web.taglib`, so these entries look wrong.
