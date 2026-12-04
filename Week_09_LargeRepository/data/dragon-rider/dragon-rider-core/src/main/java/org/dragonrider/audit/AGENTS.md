<!-- Created by Claude Code (claude-sonnet-5-5) -->
# audit

## Purpose
Auditing of feature and property usage: event model, asynchronous publishing and query definitions.

## Contents
- `Event.java` — serializable, comparable audit event; `EventBuilder.java` builds them; `EventConstants.java` holds event type/action/attribute names.
- `EventPublisher.java` — publishes events to a thread pool; `EventWorker.java` (Callable) persists one event; `PublisherThreadFactory.java` and `EventRejectedExecutionHandler.java` configure the pool.
- `EventQueryDefinition.java` — query parameters for repositories.
- `EventSeries.java` — `TreeSet<Event>` result set; `MutableHitCount.java` — counter used in hit-count maps.
- `package-info.java` — package doc.

## Subfolders
- `chart/` — chart data models (pie, bar, time series).
- `proxy/` — audit decorators around feature and property stores.
- `repository/` — `EventRepository` interface and in-memory/JDBC implementations.
