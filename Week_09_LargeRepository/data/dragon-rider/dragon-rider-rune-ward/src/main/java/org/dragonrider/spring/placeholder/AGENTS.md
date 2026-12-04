<!-- Created by Claude Code (claude-sonnet-5-5) -->
# placeholder package (org.dragonrider.spring.placeholder)

## Purpose
Replaces `@dragonriderProperty{name}` and `@dragonriderFeature{name}` placeholders in Spring bean definitions with values from DragonRider.

## Contents
- `DragonRiderPropertiesPlaceHolderConfigurer.java` - `BeanFactoryPostProcessor` + `Ordered`; `postProcessBeanFactory` visits every bean definition except itself. Setters: `setDragonRider`, `setOrder`, `setId`.
- `PropertiesPlaceHolderBeanDefinitionVisitor.java` - `BeanDefinitionVisitor` doing the substitution; constants `PLACEHOLDER_PROPERTY_PREFIX`, `PLACEHOLDER_FEATURE_PREFIX`, `PLACEHOLDER_SUFFIX` ("}").
- `package-info.java` - package docs.

## Notes for agents
- Property placeholders resolve to `Property.asString()` (recursively); feature placeholders to `String.valueOf(feature.isEnable())`.
- Unknown names throw `PropertyNotFoundException` / `FeatureNotFoundException`; circular references throw `BeanDefinitionStoreException`.
- Usually created through the `property-placeholder` XML tag (see the namespace package).
