<!-- Created by Claude Code (claude-sonnet-5-5) -->
# server (tests)

Purpose: test helper that starts an in-JVM Elasticsearch node.

## Contents
- `EmbeddedWyvernSpringServer.java` - builder: `clusterName(..)` (default `wyvernspring`), `dataDirectory(..)` (default `data`), `health(boolean)`, `start()` returning a local `Node`.
