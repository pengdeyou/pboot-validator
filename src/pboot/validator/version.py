"""The `version` module holds the version information for pboot.validator."""

from __future__ import annotations as _annotations

import sys

from pboot.validator.core import __version__ as __core_version__

__all__ = 'VERSION', 'API_LEVEL', 'version_info'

VERSION = '3.0.0'
"""The version of pboot.validator.

This version specifier is guaranteed to be compliant with the [specification],
introduced by [PEP 440].

[specification]: https://packaging.python.org/en/latest/specifications/version-specifiers/
[PEP 440]: https://peps.python.org/pep-0440/
"""

API_LEVEL = '3.0.0'
"""The API level of the model / schema surface.

`VERSION` is the package version; this constant is what feature gates read —
"does `Field` carry `UnsupportedFieldAttributeWarning`", schema `$id`
versioning — so a patch release can move without changing gating decisions.
"""

# Keep this in sync with the version constraint in the `pyproject.toml` dependencies:
_COMPATIBLE_CORE_VERSION = '3.0.0'


def version_short() -> str:
    """Return the `major.minor` part of the version.

    It returns '3.0' if the version is '3.0.0'.
    """
    return '.'.join(VERSION.split('.')[:2])


def version_info() -> str:
    """Return complete version information for pboot.validator and its dependencies."""
    import importlib.metadata
    import platform
    from pathlib import Path

    import pboot.validator._core as pdc

    from ._internal import _git as git

    # packages that the validator integrates with or that often conflict with it
    package_names = {
        'email-validator',
        'fastapi',
        'mypy',
        'pyright',
        'pboot-typing',
    }
    related_packages = []

    for dist in importlib.metadata.distributions():
        name = dist.metadata['Name']
        if name in package_names:
            related_packages.append(f'{name}-{dist.version}')

    package_dir = Path(__file__).parents[1].resolve()
    most_recent_commit = (
        git.git_revision(package_dir) if git.is_git_repo(package_dir) and git.have_git() else 'unknown'
    )

    info = {
        'validator version': VERSION,
        'validator core version': __core_version__,
        'validator core build': getattr(pdc, 'build_info', None) or pdc.build_profile,  # pyright: ignore[reportPrivateImportUsage]
        'python version': sys.version,
        'platform': platform.platform(),
        'related packages': ' '.join(related_packages),
        'commit': most_recent_commit,
    }
    return '\n'.join('{:>30} {}'.format(k + ':', str(v).replace('\n', ' ')) for k, v in info.items())


def check_core_version() -> bool:
    """Check that the installed `pboot.validator.core` module is compatible."""
    return __core_version__ == _COMPATIBLE_CORE_VERSION


def _ensure_core_version() -> None:  # pragma: no cover
    if not check_core_version():
        raise_error = True
        # Do not raise the error if pydantic is installed in editable mode (i.e. in development):
        if sys.version_info >= (3, 13):  # origin property added in 3.13
            from importlib.metadata import distribution

            dist = distribution('pboot-validator')
            if getattr(getattr(dist.origin, 'dir_info', None), 'editable', False):
                raise_error = False

        if raise_error:
            raise SystemError(
                f'The installed validator core version ({__core_version__}) is incompatible '
                f'with the current validator version, which requires {_COMPATIBLE_CORE_VERSION}. '
                "If you encounter this error, make sure the validator and its core module come from the same release."
            )


def parse_mypy_version(version: str) -> tuple[int, int, int]:
    """Parse `mypy` string version to a 3-tuple of ints.

    It parses normal version like `1.11.0` and extra info followed by a `+` sign
    like `1.11.0+dev.d6d9d8cd4f27c52edac1f537e236ec48a01e54cb.dirty`.

    Args:
        version: The mypy version string.

    Returns:
        A triple of ints, e.g. `(1, 11, 0)`.
    """
    return tuple(map(int, version.partition('+')[0].split('.')))  # pyright: ignore[reportReturnType]
