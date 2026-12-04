<!-- Created by Claude Code (claude-sonnet-5-5) -->
# knotweaver package

Root package of the Neo4j ("KnotWeaver") store: graph vocabulary constants plus the `mapper` and `store` subpackages.

## Contents
- `DragonRiderKnotWeaverConstants.java` – Cypher query strings (`QUERY_CYPHER_*`, alias `NB`) and node attribute names (`uid`, `enable`, `roles`, `description`, strategy `type`, etc.).
- `DragonRiderKnotWeaverLabels.java` – enum of node labels: `DRAGONRIDER_FEATURE`, `DRAGONRIDER_FEATURE_GROUP`, `DRAGONRIDER_PROPERTY`, `DRAGONRIDER_FEATURE_PROPERTY`, `DRAGONRIDER_FLIPPING_STRATEGY`.
- `DragonRiderKnotWeaverRelationShips.java` – enum of relationships: `STRATEGY_OF`, `MEMBER_OF`, `PROPERTY_OF`.
- `package-info.java` – package docs.

## Subfolders
- `mapper/` – node-to-domain mapping.
- `store/` – feature and property stores on Neo4j.

## Notes for agents
- Graph model: a feature node belongs to a group via `MEMBER_OF`; custom properties link to features via `PROPERTY_OF`; flipping strategies via `STRATEGY_OF`. Global properties use the `DRAGONRIDER_PROPERTY` label.
