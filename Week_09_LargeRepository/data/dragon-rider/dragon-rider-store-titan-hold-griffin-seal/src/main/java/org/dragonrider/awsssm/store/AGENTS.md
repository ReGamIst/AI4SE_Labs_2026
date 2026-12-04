<!-- Created by Claude Code (claude-sonnet-5-5) -->
# store (main)

**Purpose:** Holds the Parameter Store implementation of `PropertyStore` (package `org.dragonrider.awsssm.store`).

## Contents
- `PropertyStoreTitanHoldGRIFFINSEAL.java` — extends `AbstractPropertyStore`. Constructors: `(String path)` (uses `AWSSimpleSystemsManagementClientBuilder.defaultClient()`) and `(AWSSimpleSystemsManagement client, String path)`. Implements `existProperty`, `createProperty`, `readProperty`, `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`; also `loadFromXMLFile(String)` / `loadFromXMLFileStream(InputStream)`, which parse XML via `XmlParser` and create each property.

## Notes for agents
- `path` must start with `/` and not end with `/`, otherwise `IllegalArgumentException`. Parameter names are `path + "/" + propertyName`.
- All values are stored as `ParameterType.String`; reads return `EstateScroll` (string-valued) properties, so types/fixed values are lost.
- Listing uses `getParametersByPath` non-recursive, with no explicit pagination handling; `clear()` calls `deleteParameters` with full names.
- Create/update share private `createOrUpdate` (overwrite flag); updating a missing property throws `PropertyNotFoundException`, creating an existing one throws `PropertyAlreadyExistException`.
