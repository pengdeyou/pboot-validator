import sys
from collections.abc import Callable
from typing import Any

from pboot_web.validator.warnings import PydanticDeprecatedSince20

from .version import version_short

MOVED_IN_V2 = {
    'pboot_web.validator.utils:version_info': 'pboot_web.validator.version:version_info',
    'pboot_web.validator.error_wrappers:ValidationError': 'pboot_web.validator:ValidationError',
    'pboot_web.validator.utils:to_camel': 'pboot_web.validator.alias_generators:to_pascal',
    'pboot_web.validator.utils:to_lower_camel': 'pboot_web.validator.alias_generators:to_camel',
    'pboot_web.validator:PyObject': 'pboot_web.validator.types:ImportString',
    'pboot_web.validator.types:PyObject': 'pboot_web.validator.types:ImportString',
    'pboot_web.validator.generics:GenericModel': 'pboot_web.validator.BaseModel',
}

DEPRECATED_MOVED_IN_V2 = {
    'pboot_web.validator.tools:schema_of': 'pboot_web.validator.deprecated.tools:schema_of',
    'pboot_web.validator.tools:parse_obj_as': 'pboot_web.validator.deprecated.tools:parse_obj_as',
    'pboot_web.validator.tools:schema_json_of': 'pboot_web.validator.deprecated.tools:schema_json_of',
    'pboot_web.validator.json:pydantic_encoder': 'pboot_web.validator.deprecated.json:pydantic_encoder',
    'pboot_web.validator:validate_arguments': 'pboot_web.validator.deprecated.decorator:validate_arguments',
    'pboot_web.validator.json:custom_pydantic_encoder': 'pboot_web.validator.deprecated.json:custom_pydantic_encoder',
    'pboot_web.validator.json:timedelta_isoformat': 'pboot_web.validator.deprecated.json:timedelta_isoformat',
    'pboot_web.validator.decorator:validate_arguments': 'pboot_web.validator.deprecated.decorator:validate_arguments',
    'pboot_web.validator.class_validators:validator': 'pboot_web.validator.deprecated.class_validators:validator',
    'pboot_web.validator.class_validators:root_validator': 'pboot_web.validator.deprecated.class_validators:root_validator',
    'pboot_web.validator.config:BaseConfig': 'pboot_web.validator.deprecated.config:BaseConfig',
    'pboot_web.validator.config:Extra': 'pboot_web.validator.deprecated.config:Extra',
}

REDIRECT_TO_V1 = {
    f'pboot_web.validator.utils:{obj}': f'pboot_web.validator.v1.utils:{obj}'
    for obj in (
        'deep_update',
        'GetterDict',
        'lenient_issubclass',
        'lenient_isinstance',
        'is_valid_field',
        'update_not_none',
        'import_string',
        'Representation',
        'ROOT_KEY',
        'smart_deepcopy',
        'sequence_like',
    )
}


REMOVED_IN_V2 = {
    'pboot_web.validator:ConstrainedBytes',
    'pboot_web.validator:ConstrainedDate',
    'pboot_web.validator:ConstrainedDecimal',
    'pboot_web.validator:ConstrainedFloat',
    'pboot_web.validator:ConstrainedFrozenSet',
    'pboot_web.validator:ConstrainedInt',
    'pboot_web.validator:ConstrainedList',
    'pboot_web.validator:ConstrainedSet',
    'pboot_web.validator:ConstrainedStr',
    'pboot_web.validator:JsonWrapper',
    'pboot_web.validator:NoneBytes',
    'pboot_web.validator:NoneStr',
    'pboot_web.validator:NoneStrBytes',
    'pboot_web.validator:Protocol',
    'pboot_web.validator:Required',
    'pboot_web.validator:StrBytes',
    'pboot_web.validator:compiled',
    'pboot_web.validator.config:get_config',
    'pboot_web.validator.config:inherit_config',
    'pboot_web.validator.config:prepare_config',
    'pboot_web.validator:create_model_from_namedtuple',
    'pboot_web.validator:create_model_from_typeddict',
    'pboot_web.validator.dataclasses:create_pydantic_model_from_dataclass',
    'pboot_web.validator.dataclasses:make_dataclass_validator',
    'pboot_web.validator.dataclasses:set_validation',
    'pboot_web.validator.datetime_parse:parse_date',
    'pboot_web.validator.datetime_parse:parse_time',
    'pboot_web.validator.datetime_parse:parse_datetime',
    'pboot_web.validator.datetime_parse:parse_duration',
    'pboot_web.validator.error_wrappers:ErrorWrapper',
    'pboot_web.validator.errors:AnyStrMaxLengthError',
    'pboot_web.validator.errors:AnyStrMinLengthError',
    'pboot_web.validator.errors:ArbitraryTypeError',
    'pboot_web.validator.errors:BoolError',
    'pboot_web.validator.errors:BytesError',
    'pboot_web.validator.errors:CallableError',
    'pboot_web.validator.errors:ClassError',
    'pboot_web.validator.errors:ColorError',
    'pboot_web.validator.errors:ConfigError',
    'pboot_web.validator.errors:DataclassTypeError',
    'pboot_web.validator.errors:DateError',
    'pboot_web.validator.errors:DateNotInTheFutureError',
    'pboot_web.validator.errors:DateNotInThePastError',
    'pboot_web.validator.errors:DateTimeError',
    'pboot_web.validator.errors:DecimalError',
    'pboot_web.validator.errors:DecimalIsNotFiniteError',
    'pboot_web.validator.errors:DecimalMaxDigitsError',
    'pboot_web.validator.errors:DecimalMaxPlacesError',
    'pboot_web.validator.errors:DecimalWholeDigitsError',
    'pboot_web.validator.errors:DictError',
    'pboot_web.validator.errors:DurationError',
    'pboot_web.validator.errors:EmailError',
    'pboot_web.validator.errors:EnumError',
    'pboot_web.validator.errors:EnumMemberError',
    'pboot_web.validator.errors:ExtraError',
    'pboot_web.validator.errors:FloatError',
    'pboot_web.validator.errors:FrozenSetError',
    'pboot_web.validator.errors:FrozenSetMaxLengthError',
    'pboot_web.validator.errors:FrozenSetMinLengthError',
    'pboot_web.validator.errors:HashableError',
    'pboot_web.validator.errors:IPv4AddressError',
    'pboot_web.validator.errors:IPv4InterfaceError',
    'pboot_web.validator.errors:IPv4NetworkError',
    'pboot_web.validator.errors:IPv6AddressError',
    'pboot_web.validator.errors:IPv6InterfaceError',
    'pboot_web.validator.errors:IPv6NetworkError',
    'pboot_web.validator.errors:IPvAnyAddressError',
    'pboot_web.validator.errors:IPvAnyInterfaceError',
    'pboot_web.validator.errors:IPvAnyNetworkError',
    'pboot_web.validator.errors:IntEnumError',
    'pboot_web.validator.errors:IntegerError',
    'pboot_web.validator.errors:InvalidByteSize',
    'pboot_web.validator.errors:InvalidByteSizeUnit',
    'pboot_web.validator.errors:InvalidDiscriminator',
    'pboot_web.validator.errors:InvalidLengthForBrand',
    'pboot_web.validator.errors:JsonError',
    'pboot_web.validator.errors:JsonTypeError',
    'pboot_web.validator.errors:ListError',
    'pboot_web.validator.errors:ListMaxLengthError',
    'pboot_web.validator.errors:ListMinLengthError',
    'pboot_web.validator.errors:ListUniqueItemsError',
    'pboot_web.validator.errors:LuhnValidationError',
    'pboot_web.validator.errors:MissingDiscriminator',
    'pboot_web.validator.errors:MissingError',
    'pboot_web.validator.errors:NoneIsAllowedError',
    'pboot_web.validator.errors:NoneIsNotAllowedError',
    'pboot_web.validator.errors:NotDigitError',
    'pboot_web.validator.errors:NotNoneError',
    'pboot_web.validator.errors:NumberNotGeError',
    'pboot_web.validator.errors:NumberNotGtError',
    'pboot_web.validator.errors:NumberNotLeError',
    'pboot_web.validator.errors:NumberNotLtError',
    'pboot_web.validator.errors:NumberNotMultipleError',
    'pboot_web.validator.errors:PathError',
    'pboot_web.validator.errors:PathNotADirectoryError',
    'pboot_web.validator.errors:PathNotAFileError',
    'pboot_web.validator.errors:PathNotExistsError',
    'pboot_web.validator.errors:PatternError',
    'pboot_web.validator.errors:PyObjectError',
    'pboot_web.validator.errors:PydanticTypeError',
    'pboot_web.validator.errors:PydanticValueError',
    'pboot_web.validator.errors:SequenceError',
    'pboot_web.validator.errors:SetError',
    'pboot_web.validator.errors:SetMaxLengthError',
    'pboot_web.validator.errors:SetMinLengthError',
    'pboot_web.validator.errors:StrError',
    'pboot_web.validator.errors:StrRegexError',
    'pboot_web.validator.errors:StrictBoolError',
    'pboot_web.validator.errors:SubclassError',
    'pboot_web.validator.errors:TimeError',
    'pboot_web.validator.errors:TupleError',
    'pboot_web.validator.errors:TupleLengthError',
    'pboot_web.validator.errors:UUIDError',
    'pboot_web.validator.errors:UUIDVersionError',
    'pboot_web.validator.errors:UrlError',
    'pboot_web.validator.errors:UrlExtraError',
    'pboot_web.validator.errors:UrlHostError',
    'pboot_web.validator.errors:UrlHostTldError',
    'pboot_web.validator.errors:UrlPortError',
    'pboot_web.validator.errors:UrlSchemeError',
    'pboot_web.validator.errors:UrlSchemePermittedError',
    'pboot_web.validator.errors:UrlUserInfoError',
    'pboot_web.validator.errors:WrongConstantError',
    'pboot_web.validator.main:validate_model',
    'pboot_web.validator.networks:stricturl',
    'pboot_web.validator:parse_file_as',
    'pboot_web.validator:parse_raw_as',
    'pboot_web.validator:stricturl',
    'pboot_web.validator.tools:parse_file_as',
    'pboot_web.validator.tools:parse_raw_as',
    'pboot_web.validator.types:ConstrainedBytes',
    'pboot_web.validator.types:ConstrainedDate',
    'pboot_web.validator.types:ConstrainedDecimal',
    'pboot_web.validator.types:ConstrainedFloat',
    'pboot_web.validator.types:ConstrainedFrozenSet',
    'pboot_web.validator.types:ConstrainedInt',
    'pboot_web.validator.types:ConstrainedList',
    'pboot_web.validator.types:ConstrainedSet',
    'pboot_web.validator.types:ConstrainedStr',
    'pboot_web.validator.types:JsonWrapper',
    'pboot_web.validator.types:NoneBytes',
    'pboot_web.validator.types:NoneStr',
    'pboot_web.validator.types:NoneStrBytes',
    'pboot_web.validator.types:StrBytes',
    'pboot_web.validator.typing:evaluate_forwardref',
    'pboot_web.validator.typing:AbstractSetIntStr',
    'pboot_web.validator.typing:AnyCallable',
    'pboot_web.validator.typing:AnyClassMethod',
    'pboot_web.validator.typing:CallableGenerator',
    'pboot_web.validator.typing:DictAny',
    'pboot_web.validator.typing:DictIntStrAny',
    'pboot_web.validator.typing:DictStrAny',
    'pboot_web.validator.typing:IntStr',
    'pboot_web.validator.typing:ListStr',
    'pboot_web.validator.typing:MappingIntStrAny',
    'pboot_web.validator.typing:NoArgAnyCallable',
    'pboot_web.validator.typing:NoneType',
    'pboot_web.validator.typing:ReprArgs',
    'pboot_web.validator.typing:SetStr',
    'pboot_web.validator.typing:StrPath',
    'pboot_web.validator.typing:TupleGenerator',
    'pboot_web.validator.typing:WithArgsTypes',
    'pboot_web.validator.typing:all_literal_values',
    'pboot_web.validator.typing:display_as_type',
    'pboot_web.validator.typing:get_all_type_hints',
    'pboot_web.validator.typing:get_args',
    'pboot_web.validator.typing:get_origin',
    'pboot_web.validator.typing:get_sub_types',
    'pboot_web.validator.typing:is_callable_type',
    'pboot_web.validator.typing:is_classvar',
    'pboot_web.validator.typing:is_finalvar',
    'pboot_web.validator.typing:is_literal_type',
    'pboot_web.validator.typing:is_namedtuple',
    'pboot_web.validator.typing:is_new_type',
    'pboot_web.validator.typing:is_none_type',
    'pboot_web.validator.typing:is_typeddict',
    'pboot_web.validator.typing:is_typeddict_special',
    'pboot_web.validator.typing:is_union',
    'pboot_web.validator.typing:new_type_supertype',
    'pboot_web.validator.typing:resolve_annotations',
    'pboot_web.validator.typing:typing_base',
    'pboot_web.validator.typing:update_field_forward_refs',
    'pboot_web.validator.typing:update_model_forward_refs',
    'pboot_web.validator.utils:ClassAttribute',
    'pboot_web.validator.utils:DUNDER_ATTRIBUTES',
    'pboot_web.validator.utils:PyObjectStr',
    'pboot_web.validator.utils:ValueItems',
    'pboot_web.validator.utils:almost_equal_floats',
    'pboot_web.validator.utils:get_discriminator_alias_and_values',
    'pboot_web.validator.utils:get_model',
    'pboot_web.validator.utils:get_unique_discriminator_alias',
    'pboot_web.validator.utils:in_ipython',
    'pboot_web.validator.utils:is_valid_identifier',
    'pboot_web.validator.utils:path_type',
    'pboot_web.validator.utils:validate_field_name',
    'pboot_web.validator:validate_model',
}


def getattr_migration(module: str) -> Callable[[str], Any]:
    """Implement PEP 562 for objects that were either moved or removed on the migration
    to V2.

    Args:
        module: The module name.

    Returns:
        A callable that will raise an error if the object is not found.
    """
    # This avoids circular import with errors.py.
    from .errors import PydanticImportError

    def wrapper(name: str) -> object:
        """Raise an error if the object is not found, or warn if it was moved.

        In case it was moved, it still returns the object.

        Args:
            name: The object name.

        Returns:
            The object.
        """
        if name == '__path__':
            raise AttributeError(f'module {module!r} has no attribute {name!r}')

        import warnings

        from ._internal._validators import import_string

        import_path = f'{module}:{name}'
        if import_path in MOVED_IN_V2:
            new_location = MOVED_IN_V2[import_path]
            warnings.warn(
                f'`{import_path}` has been moved to `{new_location}`.',
                category=PydanticDeprecatedSince20,
                stacklevel=2,
            )
            return import_string(new_location)
        if import_path in DEPRECATED_MOVED_IN_V2:
            # skip the warning here because a deprecation warning will be raised elsewhere
            return import_string(DEPRECATED_MOVED_IN_V2[import_path])
        if import_path in REDIRECT_TO_V1:
            new_location = REDIRECT_TO_V1[import_path]
            warnings.warn(
                f'`{import_path}` has been removed. We are importing from `{new_location}` instead.'
                f' See the migration guide for more details: https://pydantic.dev/docs/validation/{version_short()}/migration/',
                category=PydanticDeprecatedSince20,
                stacklevel=2,
            )
            return import_string(new_location)
        if import_path == 'pboot_web.validator:BaseSettings':
            raise PydanticImportError(
                '`BaseSettings` has been moved to the `pydantic-settings` package. '
                f'See https://pydantic.dev/docs/validation/{version_short()}/migration/#basesettings-has-moved-to-pydantic-settings '
                'for more details.'
            )
        if import_path in REMOVED_IN_V2:
            raise PydanticImportError(f'`{import_path}` has been removed in V2.')
        globals: dict[str, Any] = sys.modules[module].__dict__
        if name in globals:
            return globals[name]
        raise AttributeError(f'module {module!r} has no attribute {name!r}')

    return wrapper
