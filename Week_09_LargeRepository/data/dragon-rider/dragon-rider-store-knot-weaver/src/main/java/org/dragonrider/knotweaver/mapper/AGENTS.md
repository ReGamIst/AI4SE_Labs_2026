<!-- Created by Claude Code (claude-sonnet-5-5) -->
# mapper package

Converts Neo4j graph nodes into DragonRider domain objects.

## Contents
- `KnotWeaverMapper.java` – static helpers such as `fromNode2Feature(Node)`; property mapping throws `IllegalArgumentException` when a node lacks name or value (see tests).
- `package-info.java` – package docs.
