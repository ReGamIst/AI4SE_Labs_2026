<!-- Created by Claude Code (claude-sonnet-5-5) -->
# property

## Purpose
Typed property model: named configuration values, separate from on/off features.

## Contents
- `Property.java` — abstract generic `Property<T>`.
- Typed subclasses: `PropertyBigDecimal`, `PropertyBigInteger`, `PropertyBoolean`, `PropertyByte`, `PropertyCalendar`, `PropertyClass`, `PropertyDate`, `PropertyDouble`, `PropertyFloat`, `PropertyInstant`, `PropertyInt`, `PropertyLocalDateTime`, `PropertyLogLevel` (enum TRACE..FATAL), `PropertyLong`, `PropertyShort`.
- `EstateScroll.java` — `Property<String>` (the string property).
- `BasePropertyBean.java` — base bean for JSON representation.
- `package-info.java` — package doc.

## Subfolders
- `multi/` — list/set/map multi-valued property bases.
- `store/` — `PropertyStore` interface and in-memory/JDBC implementations.
- `util/` — `PropertyFactory` and JSON bean.

## Notes for agents
- String properties use the oddly named `EstateScroll`, not `PropertyString`.
