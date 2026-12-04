<!-- Created by Claude Code (claude-sonnet-5-5) -->
# test/placeholder

## Purpose
Tests for property placeholders and autowired properties/features.

## Contents
- `PlaceHolderTest.java` - Spring JUnit4 test (`@ContextConfiguration("classpath:applicationContext-dragonrider-placeholder.xml")`) using `@DRAGONRIDERProperty` (`pInt`, `toto` not required, `pExo`) and `@DRAGONRIDERFeature` (`AwesomeFeature`, `i-dont-exist` not required).
- `PropertyExotic.java` - custom `Property<String>` subclass (used by property `pExo`).
- `SampleBean.java` - bean with `p` and `f` set through placeholders.
