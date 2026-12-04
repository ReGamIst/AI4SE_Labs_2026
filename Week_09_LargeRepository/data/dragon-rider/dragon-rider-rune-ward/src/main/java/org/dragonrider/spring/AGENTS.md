<!-- Created by Claude Code (claude-sonnet-5-5) -->
# spring package (org.dragonrider.spring)

## Purpose
Spring integration for DragonRider: field autowiring, custom XML namespace, and property placeholders.

## Subfolders
- `autowire/` - `@DRAGONRIDERFeature` / `@DRAGONRIDERProperty` annotations and the bean post-processor that injects them.
- `namespace/` - Spring XML namespace handler and bean definition parsers.
- `placeholder/` - `@dragonriderProperty{}` / `@dragonriderFeature{}` placeholder resolution in bean definitions.
