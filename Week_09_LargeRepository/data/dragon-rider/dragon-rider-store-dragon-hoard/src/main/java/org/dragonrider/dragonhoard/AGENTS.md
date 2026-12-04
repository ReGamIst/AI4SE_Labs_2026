<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragonhoard (package org.dragonrider.dragonhoard)

## Purpose
Connection handling, constants and Ektorp view repositories for the DragonHoard (CouchDB) store backend.

## Contents
- `DragonHoardConnection.java` – connection wrapper around Ektorp. Constructors: no-arg, `(url)`, and full `(dbName, host, port, userName, password, enableSsl, maxConnections, connectionTimeout, createDatabaseIfNotExists)`. Fluent setters `featureType`, `propertyType`, `eventType`, `url`, and database-name setter. Defaults: max connections 100, timeout 0, SSL off.
- `DragonHoardConstants.java` – defaults: types `dragonrider_event`, `dragonrider_feature`, `dragonrider_property`; db name `dragonrider`; port 5984; SSL port 443; protocols `http`/`https`.
- `DragonHoardFeatureView.java`, `DragonHoardPropertyView.java`, `DragonHoardEventView.java` – `DragonHoardRepositorySupport<...>` subclasses declaring an `@View(name="all")` map function that emits documents whose `type` equals the default type.

## Subfolders
- `document/` – CouchDB document classes (feature, property, event).
- `store/` – store implementations built on the connection and views.

## Notes for agents
- Ektorp classes such as `DragonHoardConnector`, `DragonHoardInstance` and `DragonHoardRepositorySupport` are project-renamed variants (in `org.ektorp` / `org.lightcouch`), not from the stock library packages.
- Source license headers mention other module names (copy-paste); ignore them.
