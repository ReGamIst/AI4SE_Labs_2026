<!-- Created by Claude Code (claude-sonnet-5-5) -->
# runeward/test

## Purpose
Fixture beans and scenario tests for `@Flip`, one subfolder per scenario.

## Subfolders
- `context/` - flipping driven by a `ToggleContext` and a custom doctrine.
- `exception/` - helper `ApplicationException`.
- `goodbye/` - `alterBean` and `alterClazz` on a goodbye service.
- `greeting/` - English/French greeting service and test.
- `limit/` - invalid-usage test expecting `IllegalArgumentException`.
- `noalterbean/` - `@Flip` without alternative target.
- `noannotation/` - beans declared in XML only.
- `service/` - `@Service`/`@Repository` stereotype beans.
- `wholeclass/` - type-level `@Flip` on an interface.
