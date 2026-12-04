<!-- Created by Claude Code (claude-sonnet-5-5) -->
# dragon-rider-store-titan-hold-griffin-seal

**Purpose:** Maven module (jar) providing a DragonRider `PropertyStore` backed by an AWS Systems Manager-style Parameter Store (SDK artifact `com.amazonaws:aws-java-sdk-ssm`).

## Contents
- `pom.xml` — parent `org.dragon-rider:dragon-rider-parent:1.8.3`; depends on `dragon-rider-core`, `httpclient`, `aws-java-sdk-ssm` (version property `titan-hold.sdk.griffin-seal.version` = 1.11.505); test deps: `dragon-rider-test`, junit, mockito, logback, spring-test. Sets `license.licenseResolver` to `../src/license`.

## Subfolders
- `src/` — main code and tests.

## Notes for agents
- Single production class: `org.dragonrider.awsssm.store.PropertyStoreTitanHoldGRIFFINSEAL`.
