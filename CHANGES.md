## 3.0.0

- Import package renamed to ``pboot_web.validator``; the Rust core follows as ``pboot_web.validator._core`` (``pboot-validator-core`` 3.0.0).

# Changelog

## 2.3.1 (2026-12-05)

-   ``pboot_web.validator.VERSION`` still said 2.2.0 after the 2.3.0 release; it is
    the value ``version_info`` and the version report read, so it now follows
    the distribution version again.


## 2.3.0 (2026-12-05)

-   ``pydantic-core`` is no longer a dependency. The Rust core is now
    ``pboot-validator-core`` (fork of pydantic-core 2.50.5), and it is imported
    as ``pboot_web.validator.core`` (the compiled module lives at
    ``pboot_web.validator._core``). ``pydantic_core`` is no longer installed by
    this package at all; import sites, the lazy ``__getattr__`` table, the
    doc links and the version check all moved to the new path. ``__path__`` is
    extended with ``pkgutil`` so a source checkout and an installed core can
    live in different directories.

## 2.2.0 (2026-12-05)

-   ``annotated_types`` is no longer a dependency. It is vendored in
    ``pboot-typing`` as ``pboot_web.typing.annotated_types`` (0.8.0, copied
    verbatim) and the twelve names the validator used now come from there.
    Together with ``pboot_web.typing`` and ``pboot_web.typing.inspection``, the
    validator's only remaining dependency is ``pydantic-core``.

## 2.1.0 (2026-12-05)

-   ``typing_extensions`` and ``typing_inspection`` are no longer
    dependencies. Both now come from ``pboot-typing``, which vendors
    typing_extensions 4.16.0 and typing_inspection 0.4.5 and exposes them as
    ``pboot_web.typing`` and ``pboot_web.typing.inspection``. The import sites changed
    their source module and nothing else, so behaviour is unchanged —
    ``typing_objects`` still discriminates ``typing`` from the backport, and
    ``repr()`` of the backported constructs still prints
    ``typing_extensions.`` because that module was copied verbatim.
-   ``version_info()`` now reports ``pboot-typing`` among the related
    distributions instead of ``typing_extensions``.
-   The source-checkout shim ``src/pboot/__init__.py`` extends ``__path__``, so
    ``pboot_web.typing`` resolves next to an installed ``pboot-web``.

## 2.0.0 (2026-12-05)

-   Import package moved from ``validator`` to ``pboot_web.validator``, so the
    distribution, the import and the framework it belongs to now share one
    name space: ``from pboot_web.validator import BaseModel``. This is a breaking
    change for application code — ``from validator import BaseModel`` stops
    working — and it is the reason for the major bump.

-   Names that had to stay as they were: ``__all__`` still exports ``validator``
    (the deprecated v1 decorator), the lazy ``__getattr__`` map still keys it as
    ``validator``, the plugin entry-point group is still ``validator``, and
    ``version.py`` looks up the ``pboot-validator`` distribution. Those are
    names inside the package, not module paths.

-   The wheel ships ``pboot-web/validator/**`` only. ``pboot-web/__init__.py`` belongs
    to the ``pboot-web`` distribution, so this package is a component of pboot-web
    rather than a standalone library.

-   Upstream's suite still passes unchanged: 10,858 passed, 121 skipped,
    27 xfailed.

## 1.0.2 (2026-12-05)

-   Import package renamed ``pboot_validator`` → ``validator``, matching
    ``pboot-kernel``'s ``kernel``. Distribution name stays ``pboot-validator``.
    Every internal import, ``__module__`` value, the lazy ``__getattr__`` map,
    the mypy plugin path, the plugin entry-point group and the migration shim's
    module names moved with it.

-   Two test-local variables had to be renamed: ``validator = pydantic.TypeAdapter(...)``
    became ``ta = validator.TypeAdapter(...)``, because after the rename the
    module and the variable share a name and the assignment shadows itself.

-   Upstream suite still green: 10858 passed, 121 skipped, 27 xfailed.

## 1.0.1 (2026-12-05)

-   Add ``UPSTREAM_VERSION = '2.14.4'`` to ``validator.version``, exported
    alongside ``VERSION``. The fork's own ``VERSION`` is ``1.0.x`` and says
    nothing about which upstream API level it implements, so feature gates
    (does ``Field`` carry ``UnsupportedFieldAttributeWarning``, which is a 2.12
    addition) have to read ``UPSTREAM_VERSION``. Without it a downstream
    ``>= (2, 12)`` check silently takes the old branch.

-   ``VERSION`` bumped to ``1.0.1`` to match the distribution.

## 1.0.0 (2026-12-05)

First release. Fork of Pydantic 2.14.4, import package `validator`.

-   Import package renamed end to end: internal imports, `__module__` values,
    the lazy `__getattr__` map, the mypy plugin path, the migration shim's
    source and target module names, and the plugin entry-point group
    (`validator` instead of `pydantic`, so pydantic plugins are not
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
