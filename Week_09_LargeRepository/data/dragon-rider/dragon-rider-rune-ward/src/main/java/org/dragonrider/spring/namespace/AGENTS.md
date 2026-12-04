<!-- Created by Claude Code (claude-sonnet-5-5) -->
# namespace package (org.dragonrider.spring.namespace)

## Purpose
Custom Spring XML namespace (`http://www.dragon-rider.org/schema/springns`) to declare a DragonRider bean and the property placeholder in XML.

## Contents
- `DragonRiderNameSpaceHandler.java` - `NamespaceHandlerSupport`; registers parsers for tags `dragonrider` and `property-placeholder`.
- `DragonRiderBeanDefinitionParser.java` - builds a `DragonRider` bean; if `fileName` is set, creates `InMemoryRelicVault` and `InMemoryPropertyStore` from that file (properties `relicvault`, `propertiesStore`); `authManager` becomes a reference set on `authorizationsManager`.
- `DRAGONRIDERPlaceHolderBeanDefinitionParser.java` - registers a `DragonRiderPropertiesPlaceHolderConfigurer` (bean id `dragonrider.placeholder`, order 2) referencing the bean named `dragonrider`.
- `DragonRiderNameSpaceConstants.java` - tag, attribute and bean-id constants (`id`, `autocreate`, `fileName`, `authManager`, `storeProperty`, `storeFeature`, `auditRepository`).
- `package-info.java` - package docs.

## Notes for agents
- Wiring: `META-INF/spring.handlers` and `spring.schemas` in main resources, XSD `springns-tags-1.4.xsd`.
- The parser only applies `fileName` and `authManager`; `autocreate` is just logged, and `storeProperty`/`storeFeature`/`auditRepository` are not handled.
- The placeholder parser hard-codes the bean reference name `dragonrider`.
- The XSD declares the element `dragon-rider` while the handler registers `dragonrider` (names look altered across the repo); check before editing XML/XSD.
