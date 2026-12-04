<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider (root)

## What this project is
dragon-rider (Maven `org.dragon-rider:dragon-rider-parent`, version 1.8.3, Java 1.8, Apache 2) is a Java **feature-toggle (feature-flipping) library**. Features can be enabled/disabled at runtime, restricted to roles/users, grouped, and flipped by custom strategies. It also manages typed configuration properties, audits feature usage, and ships many storage back ends, a web console, a REST API, a CLI and JMX/Spring integrations.

The repo is a Maven multi-module build. The root `pom.xml` is the parent POM (packaging `pom`, `<modules>` list, dependency versions). The root `src/` only holds license resources (`src/license`), not code.

**Every folder in this repository has its own `AGENTS.md`** (purpose, contents, subfolders, notes). Read the one closest to the code you are touching; this file only gives the map.

## Core concepts (dragon-rider names)
The code uses themed, non-standard class names. Translation table:

| Concept | dragon-rider name | Where |
|---|---|---|
| Facade / entry point | `DragonRider` (`check(featureId)`, `enable`, `disable`, `createFeature`, `createProperty`, `audit()`, `cache()`, ...) | core, `org.dragonrider` |
| Feature | `Feature` (uid, enabled flag, group, strategy, permissions, custom properties) | core, `org.dragonrider.core` |
| Feature store | `RelicVault` (in-memory `InMemoryRelicVault`, JDBC `RelicLedger`) | core |
| Property | `Property<T>` and typed subclasses; string property is `EstateScroll` (not `PropertyString`) | core, `property/` |
| Property store | `PropertyStore` (JDBC impl `EstateLedger`) | core, `property/store` |
| Event / audit repository | `EventRepository` (JDBC impl `SettlementLedger`, table `DRAGONRIDER_AUDIT`) | core, `audit/repository` |
| Flipping strategy | `ToggleDoctrine` (base `RevolvingDoctrine`; built-ins: white/black list, server filter, ponderation, dark launch, expression language, time-based) | core, `strategy/` |
| Execution context | `ToggleContext` | core |
| Authorizations | `AuthorizationsManager` / `AbstractAuthorizationManager` | core, `security/` |
| Cache | `DRAGONRIDERCacheManager`, `DragonRiderCacheProxy`, in-memory default | core, `cache/` |
| Key-value store SPI | `store/kv` (driver SPI + `KeyValueEventRepository`) | core |
| Web console | `DragonRiderDispatcherServlet` (full Thymeleaf console), `HeraldServlet` (embedded) | `dragon-rider-web` |
| REST API | JAX-RS/Swagger resources rooted at `/dragonrider`; Jersey 2 app `DragonRiderApiApplicationGryphonCodex` | `dragon-rider-webapi`, `-webapi-gryphon-codex` |
| CLI | "herald hall" interactive command line | `dragon-rider-herald-hall` |
| JMX | "citadel watch" MBean | `dragon-rider-citadel-watch` |

Backend names are themed renames of real technologies (e.g. sorceress-chronicle = Cassandra, storm-forge = Hazelcast, ember-forge = Ignite, phoenix-nest = Redis, shaman-scroll = MongoDB, dragon-hoard = CouchDB, titan-vault = Couchbase, goblin-vault = HBase, council-seal = Consul, raven-roost = Ehcache). Per-module `AGENTS.md` files confirm each mapping.

## Modules
`dragon-rider-core` is the only module with the central API; everything else builds on it.

| Module | One line |
|---|---|
| `dragon-rider-core` | Core API: `DragonRider`, features, properties, strategies, in-memory/JDBC/key-value stores, caching, audit, XML config. |
| `dragon-rider-test` | Reusable abstract test suites (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, ...) for testing store implementations. |
| `dragon-rider-utils-json` | Jackson JSON parsers for features/events/properties and `JsonString*Mapper` classes. |
| `dragon-rider-rune-ward` | Spring AOP integration: `@Flip` annotation, advisor, auto-proxy, XML namespace. |
| `dragon-rider-security-spring` | `AuthorizationsManager` backed by Spring Security roles. |
| `dragon-rider-citadel-watch` | Exposes toggles as Spring JMX MBeans. |
| `dragon-rider-herald-hall` | Interactive command-line administration tool. |
| `dragon-rider-web` | Servlet admin console (Thymeleaf), embedded console, JSP tags, Thymeleaf dialect. |
| `dragon-rider-webapi` | JAX-RS/Swagger REST API definitions (resources under `/dragonrider`). |
| `dragon-rider-webapi-gryphon-codex` | Jersey 2 server for the REST API plus HTTP client stores (`RelicVaultHttp`, `PropertyStoreHttp`). |
| `dragon-rider-strategy-oracle-brew` | Toggle strategy evaluated by a Drools/KIE rules engine. |
| `dragon-rider-store-rune-coffer` | Stores on any JSR-107 (JCache) provider. |
| `dragon-rider-store-storm-forge` | Hazelcast store (layer over rune-coffer). |
| `dragon-rider-store-ember-forge` | Apache Ignite store (layer over rune-coffer). |
| `dragon-rider-store-raven-roost` | Ehcache 2 stores and cache provider (Terracotta clustering). |
| `dragon-rider-store-willow-ledger` | JDBC/RDBMS stores (`TreasuryLedger`, `CustodyLedger`, `AuditLedger`). |
| `dragon-rider-store-shaman-scroll-v3` | MongoDB (driver 3.x) feature/property/event stores. |
| `dragon-rider-store-sorceress-chronicle` | Cassandra stores (DataStax driver). |
| `dragon-rider-store-dragon-hoard` | CouchDB stores (Ektorp/LightCouch). |
| `dragon-rider-store-titan-vault` | Couchbase stores (event repository is a stub). |
| `dragon-rider-store-titan-hold-phoenix-vault` | Amazon DynamoDB feature/property stores. |
| `dragon-rider-store-titan-hold-griffin-seal` | AWS Parameter Store-backed `PropertyStore`. |
| `dragon-rider-store-goblin-vault` | HBase stores. |
| `dragon-rider-store-knot-weaver` | Neo4j graph stores. |
| `dragon-rider-store-phoenix-nest` | Redis (Jedis) feature/property/event stores and cache. |
| `dragon-rider-store-council-seal` | Consul key/value stores (tests `@Ignore`d). |
| `dragon-rider-store-wyvern-spring` | Elasticsearch feature/property/event stores. |
| `dragon-rider-store-guild-charter` | Adapter between `PropertyStore` and Apache Commons Configuration. |
| `dragon-rider-store-ember-ledger` | Adapter between `PropertyStore` and Netflix Archaius. |
| `dragon-rider-store-spring-sky-charter` | Spring Cloud Config property source/read-only store. Work in progress, **not listed in the root `<modules>`**, parent version `1.6.6-SNAPSHOT`, depends on a `dragon-rider-spring-boot-starter` that is not in this repo. |

## Module dependencies
```
dragon-rider-core            (no internal deps; base of everything)
 ├─ dragon-rider-test        (test-scope helper for nearly all modules)
 ├─ dragon-rider-utils-json
 │   └─ used by: most NoSQL stores (council-seal, dragon-hoard, goblin-vault, knot-weaver,
 │      phoenix-nest, raven-roost, sorceress-chronicle, titan-vault, titan-hold-phoenix-vault)
 │      and webapi-gryphon-codex
 ├─ rune-ward, security-spring, citadel-watch, webapi, strategy-oracle-brew
 ├─ store-willow-ledger, store-guild-charter, store-shaman-scroll-v3, store-wyvern-spring,
 │  store-titan-hold-griffin-seal            (depend on core directly)
 ├─ store-rune-coffer
 │   ├─ store-storm-forge   (Hazelcast)
 │   ├─ store-ember-forge   (Ignite)
 │   └─ herald-hall         (also depends on rune-ward)
 ├─ store-guild-charter
 │   └─ store-ember-ledger  (Archaius)
 └─ webapi
     └─ webapi-gryphon-codex (also utils-json)
```
Rules of thumb: stores and integrations depend only on `dragon-rider-core` (plus `utils-json` for JSON serialization); no store depends on another except the rune-coffer and guild-charter families above. `dragon-rider-web` is core-based. Note that the real dependency list is in each module's `pom.xml`; check it before relying on this diagram. The reactor build order in the root `pom.xml` is core, rune-ward, test, herald-hall, citadel-watch, web, webapi, gryphon-codex, utils-json, security-spring, strategy-oracle-brew, then the stores.

## Where to look for common tasks

**Choose a store.**
- Evaluation/tests/no persistence: `InMemoryRelicVault` in core.
- Relational DB: core `RelicLedger` / `EstateLedger` / `SettlementLedger` (plain Spring JDBC) or `dragon-rider-store-willow-ledger`.
- Document/NoSQL: shaman-scroll-v3 (MongoDB), dragon-hoard (CouchDB), titan-vault (Couchbase), sorceress-chronicle (Cassandra), wyvern-spring (Elasticsearch), knot-weaver (Neo4j), goblin-vault (HBase), phoenix-nest (Redis), council-seal (Consul), titan-hold-phoenix-vault (DynamoDB).
- Distributed cache grids: rune-coffer (any JCache), storm-forge (Hazelcast), ember-forge (Ignite), raven-roost (Ehcache).
- Properties only: titan-hold-griffin-seal (AWS parameters), guild-charter (Commons Configuration), ember-ledger (Archaius).
- Remote/centralised: webapi-gryphon-codex client stores (`RelicVaultHttp`, `PropertyStoreHttp`) talking to a server exposing the REST API.
- Each store module's `AGENTS.md` lists its entry-point classes (`RelicVault*`, `PropertyStore*`, `EventRepository*`, a `*Connection` class). Not every store provides an event repository.
- To add/test a new store, extend the abstract classes in `dragon-rider-test`.

**Set up the web console.** `dragon-rider-web` (`DragonRiderDispatcherServlet` for the full console, `HeraldServlet` for the embedded one). For a REST API instead/as well, use `dragon-rider-webapi` + `dragon-rider-webapi-gryphon-codex`. Restrict access with an `AuthorizationsManager` (`dragon-rider-security-spring` for Spring Security). Command-line alternative: `dragon-rider-herald-hall`.

**Database schemas.**
- JDBC: `dragon-rider-core/src/main/resources/schema-ddl.sql` (also `schema-ddl-db2.sql`, `schema-drop.sql`). Tables: `DRAGONRIDER_FEATURES`, `DRAGONRIDER_ROLES`, `DRAGONRIDER_CUSTOM_PROPERTIES`, `DRAGONRIDER_PROPERTIES`, `DRAGONRIDER_AUDIT`. SQL strings and column names live in `dragon-rider-core/.../store/JdbcStoreConstants.java`; keep the DDL in sync with it. `DragonRider.createSchema()` / store `createSchema()` create schemas.
- XML feature/property configuration: XSDs `dragon-rider-1.2.0.xsd` ... `dragon-rider-1.6.xsd` in the same resources folder; parsing is in core `conf/`.
- NoSQL: see the store module's `AGENTS.md`/README (e.g. Cassandra `createSchema()`, Couchbase buckets/indexes in titan-vault `README.md`, HBase tables in goblin-vault `README.MD`, DynamoDB templates in titan-hold-phoenix-vault).

**Spring integration.** `dragon-rider-rune-ward` (`@Flip`, `FeatureAdvisor`, `FeatureAutoProxy`, XML namespace, property placeholders), `dragon-rider-security-spring` (Spring Security roles), `dragon-rider-citadel-watch` (JMX), `dragon-rider-store-willow-ledger` / core JDBC stores (Spring JDBC `DataSource`), `dragon-rider-store-spring-sky-charter` (Spring Cloud Config, unfinished).

**Flipping strategies.** Built-in in `dragon-rider-core/.../strategy` (`el/`, `time/` sub-packages). Custom: extend `RevolvingDoctrine`. Rules-engine based: `dragon-rider-strategy-oracle-brew`.

**Caching.** `DragonRider.cache(...)` with `DRAGONRIDERCacheManager` (core `cache/`), plus provider modules (rune-coffer, raven-roost, phoenix-nest).

**Auditing/statistics.** Core `audit/` (`EventRepository`, charts, proxies).

## Known inconsistencies worth knowing
- The module-level READMEs/pom of some modules disagree with the code (e.g. herald-hall `mainClass`, citadel-watch ObjectName); each module's `AGENTS.md` records these.
- Several store modules have `@Ignore`d tests or need external services (Consul, Docker/LocalStack, Redis, Cassandra).
