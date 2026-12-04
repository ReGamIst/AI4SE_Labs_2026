<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test resources

## Purpose
Spring XML contexts and DragonRider configuration used by the tests.

## Contents
- `applicationContext-dragon-rider-rune-ward-test.xml` - component-scan plus a `DragonRider` bean with `autocreate=true`.
- `applicationContext-dragon-rider-placeholder.xml` - uses the `dragon-rider` namespace: `<dragon-rider:dragon-rider fileName="dragon-rider-test.xml" autocreate="true"/>`, `<dragon-rider:property-placeholder/>`, and a bean `pp` (`SampleBean`) with `@dragon-riderProperty{pInt}` / `@dragon-riderFeature{AwesomeFeature}`.
- `applicationContext-no-annotation.xml` - XML-only beans (`greeting.noannotation.english/french`, `ff.advisor`, `ff.autoproxy`).
- `dragon-rider-test.xml` - DragonRider store: feature `AwesomeFeature` (enabled) and properties (`a`, `today`, `pExo`, `c`, `d`, `e`, `pInt`, `logLevel`).
- `springctx-dragonridertags-1.xml`, `-2.xml`, `-3.xml` - contexts for autowiring-annotation tests.

## Notes for agents
- Names inside these files (e.g. `org.dragon-rider.rune-ward...`, `dragon-rider` bean id) differ from the Java packages (`org.dragonrider.runeward`) and from the file names tests reference; verify before running.
