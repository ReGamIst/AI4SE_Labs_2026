<!-- Created by Claude Code (claude-sonnet-5-5) -->
# org.dragonrider.citadelwatch (tests)

## Purpose
Tests for the MBeans plus a manual sample.

## Contents
- `DRAGONRIDERMBeanTest.java` — Spring-based JUnit test of `DRAGONRIDERMBean` (features status, enable/disable, auth roles add/remove/get).
- `SampleCITADELWATCH.java` — `main` demo registering a sample bean via JMX; has an inner bean with `getNom`/`getValeur`/`setValeur`.

## Subfolders
- `client/` — tests for the client stubs.
