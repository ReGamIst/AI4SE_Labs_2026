<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-titan-hold-phoenix-vault

## Purpose
Maven module providing an Amazon DynamoDB-backed store for dragon-rider: a feature store (`RelicVault`) and a property store. It is the "phoenix-vault" implementation of the "titan-hold" (AWS) store family.

## Contents
- `pom.xml` — module `dragon-rider-store-titan-hold-phoenix-vault` (parent `dragon-rider-parent`). Depends on `dragon-rider-core`, `dragon-rider-utils-json`, `aws-java-sdk-dynamodb`, httpclient, slf4j. Test deps: `dragon-rider-test`, junit, mockito, logback, `localstack-utils`, spring-test.

## Subfolders
- `src/` — main code, config templates, site docs and tests.

## Notes for agents
- Integration tests (`*IT`) run against LocalStack in Docker.
