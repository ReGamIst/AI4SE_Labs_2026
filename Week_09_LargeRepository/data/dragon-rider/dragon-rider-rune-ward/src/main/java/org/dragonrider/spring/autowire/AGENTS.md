<!-- Created by Claude Code (claude-sonnet-5-5) -->
# autowire package (org.dragonrider.spring.autowire)

## Purpose
Field injection of DragonRider features and properties into Spring beans via annotations.

## Contents
- `DRAGONRIDERFeature.java` - field/method/parameter annotation: `value` (feature name), `required` (default true).
- `DRAGONRIDERProperty.java` - same shape for properties: `value` (property name), `required` (default true).
- `AutowiredDRAGONRIDERBeanPostProcessor.java` - `BeanPostProcessor` (`@Component("dragonrider.autowiringpostprocessor")`); in `postProcessAfterInitialization` scans all fields (including superclasses) and injects values read from `dragonrider.getRelicVault()` / `getPropertiesStore()`.
- `package-info.java` - package docs.

## Notes for agents
- Feature fields may be `Feature`, `Boolean` or `boolean` (value = `isEnable()`); other types throw IllegalArgumentException.
- Property fields may be `Property`, the property's parameterized type, or the matching primitive (int, long, double, byte, boolean, short, char, float).
- A missing target with `required=true` throws IllegalArgumentException; otherwise a warning is logged and the field is left untouched.
- Injection is a one-time snapshot at bean init, not live.
