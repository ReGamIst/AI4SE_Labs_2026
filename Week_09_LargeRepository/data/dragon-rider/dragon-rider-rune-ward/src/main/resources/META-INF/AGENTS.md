<!-- Created by Claude Code (claude-sonnet-5-5) -->
# META-INF (main resources)

## Purpose
Spring namespace registration files.

## Contents
- `spring.handlers` - maps `http://www.dragon-rider.org/schema/springns` to `org.dragon-rider.spring.namespace.DragonRiderNameSpaceHandler`.
- `spring.schemas` - maps `http://www.dragon-rider.org/schema/springns/springns-tags-1.4.xsd` to the classpath file `springns-tags-1.4.xsd`.

## Notes for agents
- The handler class name uses package `org.dragon-rider...` (with hyphen) whereas the Java sources are in `org.dragonrider...`; verify before relying on it.
