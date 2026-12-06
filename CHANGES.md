# Changelog

## 3.0.0

-   Import package renamed to ``pboot.validator``.
-   The compiled core is ``pboot-validator-core`` 3.0, imported as
    ``pboot.validator.core`` (extension module at ``pboot.validator._core``), so
    a source checkout and an installed core can live in different directories.
-   Model and schema API, JSON Schema generation, the mypy plugin and the
    ``pboot-validator`` CLI all follow the ``pboot`` names; validation errors
    link to ``docs/errors.md``.
-   Test suite: 10,873 passed.

_This changelog starts at the current major release; earlier numbering is retired._
