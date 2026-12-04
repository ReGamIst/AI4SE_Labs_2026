<!-- Created by Claude Code (claude-sonnet-5-5) -->
# resources/domain

## Purpose
JSON-serialisable API beans (DTOs) returned or accepted by the REST resources in the parent package. They map core domain objects to the web API representation.

## Contents
- `FeatureApiBean`, `GroupApiBean`, `GroupDescApiBean` – feature and group representations.
- `PropertyApiBean`, `PropertyStoreApiBean` – property and property store.
- `RelicVaultApiBean`, `ToggleDoctrineApiBean`, `AuthorizationsManagerApiBean`, `EventRepositoryApiBean`, `CacheApiBean` – feature store, strategy, authorization manager, event repository and cache descriptions.
- `FeatureMonitoringApiBean` – feature monitoring data.
- `BarChartApiBean`, `BarSeriesApiBean`, `PieChartApiBean`, `PieSectorApiBean` – chart data for monitoring.
- `DragonRiderStatusApiBean` – final class for overall status.
- `package-info.java` – package documentation.

## Subfolders
None.

## Notes for agents
- Naming convention is `<Concept>ApiBean`; the "RelicVault" is the feature store and "ToggleDoctrine" the strategy, as named in the resource classes.
