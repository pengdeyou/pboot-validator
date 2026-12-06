from __future__ import annotations as _annotations

from typing import TYPE_CHECKING, Any, TypedDict, cast
from warnings import warn

if TYPE_CHECKING:
    from ..config import JsonDict, JsonSchemaExtraCallable
    from ._schema_generation_shared import (
        GetJsonSchemaFunction,
    )


class CoreMetadata(TypedDict, total=False):
    """A `TypedDict` for holding the metadata dict of the schema.

    Attributes:
        pboot_js_functions: List of JSON schema functions that resolve refs during application.
        pboot_js_annotation_functions: List of JSON schema functions that don't resolve refs during application.
        pboot_js_prefer_positional_arguments: Whether JSON schema generator will
            prefer positional over keyword arguments for an 'arguments' schema.
            custom validation function. Only applies to before, plain, and wrap validators.
        pboot_js_updates: key / value pair updates to apply to the JSON schema for a type.
        pboot_js_extra: WIP, either key/value pair updates to apply to the JSON schema, or a custom callable.
        pboot_internal_union_tag_key: Used internally by the `Tag` metadata to specify the tag used for a discriminated union.
        pboot_internal_union_discriminator: Used internally to specify the discriminator value for a discriminated union
            when the discriminator was applied to a `'definition-ref'` schema, and that reference was missing at the time
            of the annotation application.

    TODO: Perhaps we should move this structure to pydantic-core. At the moment, though,
    it's easier to iterate on if we leave it in pydantic until we feel there is a semi-stable API.

    TODO: It's unfortunate how functionally oriented JSON schema generation is, especially that which occurs during
    the core schema generation process. It's inevitable that we need to store some json schema related information
    on core schemas, given that we generate JSON schemas directly from core schemas. That being said, debugging related
    issues is quite difficult when JSON schema information is disguised via dynamically defined functions.
    """

    pboot_js_functions: list[GetJsonSchemaFunction]
    pboot_js_annotation_functions: list[GetJsonSchemaFunction]
    pboot_js_prefer_positional_arguments: bool
    pboot_js_updates: JsonDict
    pboot_js_extra: JsonDict | JsonSchemaExtraCallable
    pboot_internal_union_tag_key: str
    pboot_internal_union_discriminator: str


def update_core_metadata(
    core_metadata: Any,
    /,
    *,
    pboot_js_functions: list[GetJsonSchemaFunction] | None = None,
    pboot_js_annotation_functions: list[GetJsonSchemaFunction] | None = None,
    pboot_js_updates: JsonDict | None = None,
    pboot_js_extra: JsonDict | JsonSchemaExtraCallable | None = None,
) -> None:
    from ..json_schema import PbootJsonSchemaWarning

    """Update CoreMetadata instance in place. When we make modifications in this function, they
    take effect on the `core_metadata` reference passed in as the first (and only) positional argument.

    First, cast to `CoreMetadata`, then finish with a cast to `dict[str, Any]` for core schema compatibility.
    We do this here, instead of before / after each call to this function so that this typing hack
    can be easily removed if/when we move `CoreMetadata` to `pydantic-core`.

    For parameter descriptions, see `CoreMetadata` above.
    """
    core_metadata = cast(CoreMetadata, core_metadata)

    if pboot_js_functions:
        core_metadata.setdefault('pboot_js_functions', []).extend(pboot_js_functions)

    if pboot_js_annotation_functions:
        core_metadata.setdefault('pboot_js_annotation_functions', []).extend(pboot_js_annotation_functions)

    if pboot_js_updates:
        if (existing_updates := core_metadata.get('pboot_js_updates')) is not None:
            core_metadata['pboot_js_updates'] = {**existing_updates, **pboot_js_updates}
        else:
            core_metadata['pboot_js_updates'] = pboot_js_updates

    if pboot_js_extra is not None:
        existing_pboot_js_extra = core_metadata.get('pboot_js_extra')
        if existing_pboot_js_extra is None:
            core_metadata['pboot_js_extra'] = pboot_js_extra
        if isinstance(existing_pboot_js_extra, dict):
            if isinstance(pboot_js_extra, dict):
                core_metadata['pboot_js_extra'] = {**existing_pboot_js_extra, **pboot_js_extra}
            if callable(pboot_js_extra):
                warn(
                    'Composing `dict` and `callable` type `json_schema_extra` is not supported.'
                    'The `callable` type is being ignored.'
                    "If you'd like support for this behavior, please open an issue on validator.",
                    PbootJsonSchemaWarning,
                )
        if callable(existing_pboot_js_extra):
            # if ever there's a case of a callable, we'll just keep the last json schema extra spec
            core_metadata['pboot_js_extra'] = pboot_js_extra
