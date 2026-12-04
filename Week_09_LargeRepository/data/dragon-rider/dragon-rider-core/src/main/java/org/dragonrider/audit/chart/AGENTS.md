<!-- Created by Claude Code (claude-sonnet-5-5) -->
# audit/chart

## Purpose
Serializable chart data models returned by the audit repositories for usage statistics.

## Contents
- `AbstractChart.java` — base class of all charts.
- `PieChart.java` — pie chart (hit counts per feature/host/user/source).
- `BarChart.java` — bar chart variant of the same data.
- `TimeSeriesChart.java` — usage history over time (see `EventRepository.getFeatureUsageHistory`).
- `Serie.java` — generic `Serie<V>` data series used by charts.
- `package-info.java` — package doc.

## Subfolders
None.
