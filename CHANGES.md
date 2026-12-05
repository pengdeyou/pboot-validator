# Changelog

## 1.0.1 (2026-12-05)

-   Add ``UPSTREAM_VERSION = '2.14.4'`` to ``pboot_validator.version``, exported
    alongside ``VERSION``. The fork's own ``VERSION`` is ``1.0.x`` and says
    nothing about which upstream API level it implements, so feature gates
    (does ``Field`` carry ``UnsupportedFieldAttributeWarning``, which is a 2.12
    addition) have to read ``UPSTREAM_VERSION``. Without it a downstream
    ``>= (2, 12)`` check silently takes the old branch.

-   ``VERSION`` bumped to ``1.0.1`` to match the distribution.

## 1.0.0 (2026-12-05)

First release. Fork of Pydantic 2.14.4, import package `pboot_validator`.

-   Import package renamed end to end: internal imports, `__module__` values,
    the lazy `__getattr__` map, the mypy plugin path, the migration shim's
    source and target module names, and the plugin entry-point group
    (`pboot_validator` instead of `pydantic`, so pydantic plugins are not
    silently loaded into this engine).
-   `VERSION` set to `1.0.0` — this is the fork's own version line, not a
    continuation of upstream 2.x. `_COMPATIBLE_PYDANTIC_CORE_VERSION` stays
    pinned to `2.50.5`, the upstream core this fork was cut against.
-   `from pydantic_core` imports left untouched: the Rust core is not forked,
    only pinned. Validation semantics stay upstream's compiled code.
-   Documentation URLs (`pydantic.dev`, `errors.pydantic.dev`) left pointing at
    upstream: they describe upstream's error codes, which is what the messages
    are quoting.
-   Upstream test suite carried over: 10858 passed, 121 skipped, 27 xfailed
    on Python 3.13.12 (mypy plugin tests, benchmarks and the docs notebooks
    excluded — they need extras and a built docs tree).
-   Verified independent of the real `pydantic`: with `pydantic` blocked in
    `sys.meta_path`, the model/type/schema/generics suite still runs
    (1782 passed).
