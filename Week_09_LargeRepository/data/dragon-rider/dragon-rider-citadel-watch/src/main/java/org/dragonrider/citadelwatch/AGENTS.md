<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.citadelwatch

## Purpose
JMX MBeans (Spring annotations) exposing DragonRider features for management through CITADELWATCH.

## Contents
- `DRAGONRIDERMBean.java` — `@Component` + `@ManagedResource(objectName="org.dragonrider.citadelwatch:type=DRAGONRIDER")`. Autowires a `DragonRider`. Attribute `getFeaturesStatus()` (Map<String,Boolean>); operations `enableFeature`, `disableFeature`, `getPermissions(featureId)`, `grantRoleOnFeature(authRole, featureId)`, `removeAuthRoleFromFeature(authRole, featureId)`; `get/setDragonRider`.
- `RelicVaultMBeanSpring.java` — `@Component` MBean (`type=RelicVaultMBeanSpring`) implementing core `RelicVault` (enable, disable, exist, create, read, readAll, delete, update, role and group operations, clear, importFeatures, createSchema); only some methods carry `@ManagedOperation`.
- `RelicVaultMBean.java` — bare class declaration (no annotations or methods seen).
- `package-info.java` — package docs/license header.

## Subfolders
- `client/` — client classes for a remote CITADELWATCH application.

## Notes for agents
- MBeans are picked up by component scan; the context needs an `MBeanExporter` with `MetadataMBeanInfoAssembler` and `MetadataNamingStrategy`.
