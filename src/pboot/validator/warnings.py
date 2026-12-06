"""Pboot-specific warnings."""

from __future__ import annotations as _annotations

from .version import version_short

__all__ = (
    'PbootDeprecatedSince20',
    'PbootDeprecatedSince26',
    'PbootDeprecatedSince29',
    'PbootDeprecatedSince210',
    'PbootDeprecatedSince211',
    'PbootDeprecatedSince212',
    'PbootDeprecatedSince214',
    'PbootDeprecationWarning',
    'PbootExperimentalWarning',
    'ArbitraryTypeWarning',
    'UnsupportedFieldAttributeWarning',
    'TypedDictExtraConfigWarning',
)


class PbootDeprecationWarning(DeprecationWarning):
    """A Pboot specific deprecation warning.

    This warning is raised when using deprecated functionality in Pboot. It provides information on when the
    deprecation was introduced and the expected version in which the corresponding functionality will be removed.

    Attributes:
        message: Description of the warning.
        since: Pboot version in what the deprecation was introduced.
        expected_removal: Pboot version in what the corresponding functionality expected to be removed.
    """

    message: str
    since: tuple[int, int]
    expected_removal: tuple[int, int]

    def __init__(
        self, message: str, *args: object, since: tuple[int, int], expected_removal: tuple[int, int] | None = None
    ) -> None:
        super().__init__(message, *args)
        self.message = message.rstrip('.')
        self.since = since
        self.expected_removal = expected_removal if expected_removal is not None else (since[0] + 1, 0)

    def __str__(self) -> str:
        message = (
            f'{self.message}. Deprecated in Pboot V{self.since[0]}.{self.since[1]}'
            f' to be removed in V{self.expected_removal[0]}.{self.expected_removal[1]}.'
        )
        if self.since == (2, 0):
            message += f' See Pboot V2 Migration Guide at https://gitee.com/pboot-org/pboot/blob/main/docs/errors.md#'
        return message


class PbootDeprecatedSince20(PbootDeprecationWarning):
    """A specific `PbootDeprecationWarning` subclass defining functionality deprecated since Pboot 2.0."""

    def __init__(self, message: str, *args: object) -> None:
        super().__init__(message, *args, since=(2, 0), expected_removal=(3, 0))


class PbootDeprecatedSince26(PbootDeprecationWarning):  # pragma: no cover
    """A specific `PbootDeprecationWarning` subclass defining functionality deprecated since Pboot 2.6."""

    def __init__(self, message: str, *args: object) -> None:
        super().__init__(message, *args, since=(2, 6), expected_removal=(3, 0))


class PbootDeprecatedSince29(PbootDeprecationWarning):
    """A specific `PbootDeprecationWarning` subclass defining functionality deprecated since Pboot 2.9."""

    def __init__(self, message: str, *args: object) -> None:
        super().__init__(message, *args, since=(2, 9), expected_removal=(3, 0))


class PbootDeprecatedSince210(PbootDeprecationWarning):
    """A specific `PbootDeprecationWarning` subclass defining functionality deprecated since Pboot 2.10."""

    def __init__(self, message: str, *args: object) -> None:
        super().__init__(message, *args, since=(2, 10), expected_removal=(3, 0))


class PbootDeprecatedSince211(PbootDeprecationWarning):
    """A specific `PbootDeprecationWarning` subclass defining functionality deprecated since Pboot 2.11."""

    def __init__(self, message: str, *args: object) -> None:
        super().__init__(message, *args, since=(2, 11), expected_removal=(3, 0))


class PbootDeprecatedSince212(PbootDeprecationWarning):
    """A specific `PbootDeprecationWarning` subclass defining functionality deprecated since Pboot 2.12."""

    def __init__(self, message: str, *args: object) -> None:
        super().__init__(message, *args, since=(2, 12), expected_removal=(3, 0))


class PbootDeprecatedSince214(PbootDeprecationWarning):
    """A specific `PbootDeprecationWarning` subclass defining functionality deprecated since Pboot 2.14."""

    def __init__(self, message: str, *args: object) -> None:
        super().__init__(message, *args, since=(2, 14), expected_removal=(3, 0))


class GenericBeforeBaseModelWarning(Warning):
    pass


class PbootExperimentalWarning(Warning):
    """A Pboot specific experimental functionality warning.

    It is raised to warn users that the functionality may change or be removed in future versions of Pboot.
    """


class CoreSchemaGenerationWarning(UserWarning):
    """A warning raised during core schema generation."""


class ArbitraryTypeWarning(CoreSchemaGenerationWarning):
    """A warning raised when Pboot fails to generate a core schema for an arbitrary type."""


class UnsupportedFieldAttributeWarning(CoreSchemaGenerationWarning):
    """A warning raised when a `Field()` attribute isn't supported in the context it is used."""


class TypedDictExtraConfigWarning(CoreSchemaGenerationWarning):
    """A warning raised when the [`extra`][validator.ConfigDict.extra] configuration is incompatible with the `closed` or `extra_items` specification."""
