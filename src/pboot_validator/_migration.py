import sys
from collections.abc import Callable
from typing import Any

from pboot_validator.warnings import PydanticDeprecatedSince20

from .version import version_short

MOVED_IN_V2 = {
    'pboot_validator.utils:version_info': 'pboot_validator.version:version_info',
    'pboot_validator.error_wrappers:ValidationError': 'pboot_validator:ValidationError',
    'pboot_validator.utils:to_camel': 'pboot_validator.alias_generators:to_pascal',
    'pboot_validator.utils:to_lower_camel': 'pboot_validator.alias_generators:to_camel',
    'pboot_validator:PyObject': 'pboot_validator.types:ImportString',
    'pboot_validator.types:PyObject': 'pboot_validator.types:ImportString',
    'pboot_validator.generics:GenericModel': 'pboot_validator.BaseModel',
}

DEPRECATED_MOVED_IN_V2 = {
    'pboot_validator.tools:schema_of': 'pboot_validator.deprecated.tools:schema_of',
    'pboot_validator.tools:parse_obj_as': 'pboot_validator.deprecated.tools:parse_obj_as',
    'pboot_validator.tools:schema_json_of': 'pboot_validator.deprecated.tools:schema_json_of',
    'pboot_validator.json:pydantic_encoder': 'pboot_validator.deprecated.json:pydantic_encoder',
    'pboot_validator:validate_arguments': 'pboot_validator.deprecated.decorator:validate_arguments',
    'pboot_validator.json:custom_pydantic_encoder': 'pboot_validator.deprecated.json:custom_pydantic_encoder',
    'pboot_validator.json:timedelta_isoformat': 'pboot_validator.deprecated.json:timedelta_isoformat',
    'pboot_validator.decorator:validate_arguments': 'pboot_validator.deprecated.decorator:validate_arguments',
    'pboot_validator.class_validators:validator': 'pboot_validator.deprecated.class_validators:validator',
    'pboot_validator.class_validators:root_validator': 'pboot_validator.deprecated.class_validators:root_validator',
    'pboot_validator.config:BaseConfig': 'pboot_validator.deprecated.config:BaseConfig',
    'pboot_validator.config:Extra': 'pboot_validator.deprecated.config:Extra',
}

REDIRECT_TO_V1 = {
    f'pboot_validator.utils:{obj}': f'pboot_validator.v1.utils:{obj}'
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
    'pboot_validator:ConstrainedBytes',
    'pboot_validator:ConstrainedDate',
    'pboot_validator:ConstrainedDecimal',
    'pboot_validator:ConstrainedFloat',
    'pboot_validator:ConstrainedFrozenSet',
    'pboot_validator:ConstrainedInt',
    'pboot_validator:ConstrainedList',
    'pboot_validator:ConstrainedSet',
    'pboot_validator:ConstrainedStr',
    'pboot_validator:JsonWrapper',
    'pboot_validator:NoneBytes',
    'pboot_validator:NoneStr',
    'pboot_validator:NoneStrBytes',
    'pboot_validator:Protocol',
    'pboot_validator:Required',
    'pboot_validator:StrBytes',
    'pboot_validator:compiled',
    'pboot_validator.config:get_config',
    'pboot_validator.config:inherit_config',
    'pboot_validator.config:prepare_config',
    'pboot_validator:create_model_from_namedtuple',
    'pboot_validator:create_model_from_typeddict',
    'pboot_validator.dataclasses:create_pydantic_model_from_dataclass',
    'pboot_validator.dataclasses:make_dataclass_validator',
    'pboot_validator.dataclasses:set_validation',
    'pboot_validator.datetime_parse:parse_date',
    'pboot_validator.datetime_parse:parse_time',
    'pboot_validator.datetime_parse:parse_datetime',
    'pboot_validator.datetime_parse:parse_duration',
    'pboot_validator.error_wrappers:ErrorWrapper',
    'pboot_validator.errors:AnyStrMaxLengthError',
    'pboot_validator.errors:AnyStrMinLengthError',
    'pboot_validator.errors:ArbitraryTypeError',
    'pboot_validator.errors:BoolError',
    'pboot_validator.errors:BytesError',
    'pboot_validator.errors:CallableError',
    'pboot_validator.errors:ClassError',
    'pboot_validator.errors:ColorError',
    'pboot_validator.errors:ConfigError',
    'pboot_validator.errors:DataclassTypeError',
    'pboot_validator.errors:DateError',
    'pboot_validator.errors:DateNotInTheFutureError',
    'pboot_validator.errors:DateNotInThePastError',
    'pboot_validator.errors:DateTimeError',
    'pboot_validator.errors:DecimalError',
    'pboot_validator.errors:DecimalIsNotFiniteError',
    'pboot_validator.errors:DecimalMaxDigitsError',
    'pboot_validator.errors:DecimalMaxPlacesError',
    'pboot_validator.errors:DecimalWholeDigitsError',
    'pboot_validator.errors:DictError',
    'pboot_validator.errors:DurationError',
    'pboot_validator.errors:EmailError',
    'pboot_validator.errors:EnumError',
    'pboot_validator.errors:EnumMemberError',
    'pboot_validator.errors:ExtraError',
    'pboot_validator.errors:FloatError',
    'pboot_validator.errors:FrozenSetError',
    'pboot_validator.errors:FrozenSetMaxLengthError',
    'pboot_validator.errors:FrozenSetMinLengthError',
    'pboot_validator.errors:HashableError',
    'pboot_validator.errors:IPv4AddressError',
    'pboot_validator.errors:IPv4InterfaceError',
    'pboot_validator.errors:IPv4NetworkError',
    'pboot_validator.errors:IPv6AddressError',
    'pboot_validator.errors:IPv6InterfaceError',
    'pboot_validator.errors:IPv6NetworkError',
    'pboot_validator.errors:IPvAnyAddressError',
    'pboot_validator.errors:IPvAnyInterfaceError',
    'pboot_validator.errors:IPvAnyNetworkError',
    'pboot_validator.errors:IntEnumError',
    'pboot_validator.errors:IntegerError',
    'pboot_validator.errors:InvalidByteSize',
    'pboot_validator.errors:InvalidByteSizeUnit',
    'pboot_validator.errors:InvalidDiscriminator',
    'pboot_validator.errors:InvalidLengthForBrand',
    'pboot_validator.errors:JsonError',
    'pboot_validator.errors:JsonTypeError',
    'pboot_validator.errors:ListError',
    'pboot_validator.errors:ListMaxLengthError',
    'pboot_validator.errors:ListMinLengthError',
    'pboot_validator.errors:ListUniqueItemsError',
    'pboot_validator.errors:LuhnValidationError',
    'pboot_validator.errors:MissingDiscriminator',
    'pboot_validator.errors:MissingError',
    'pboot_validator.errors:NoneIsAllowedError',
    'pboot_validator.errors:NoneIsNotAllowedError',
    'pboot_validator.errors:NotDigitError',
    'pboot_validator.errors:NotNoneError',
    'pboot_validator.errors:NumberNotGeError',
    'pboot_validator.errors:NumberNotGtError',
    'pboot_validator.errors:NumberNotLeError',
    'pboot_validator.errors:NumberNotLtError',
    'pboot_validator.errors:NumberNotMultipleError',
    'pboot_validator.errors:PathError',
    'pboot_validator.errors:PathNotADirectoryError',
    'pboot_validator.errors:PathNotAFileError',
    'pboot_validator.errors:PathNotExistsError',
    'pboot_validator.errors:PatternError',
    'pboot_validator.errors:PyObjectError',
    'pboot_validator.errors:PydanticTypeError',
    'pboot_validator.errors:PydanticValueError',
    'pboot_validator.errors:SequenceError',
    'pboot_validator.errors:SetError',
    'pboot_validator.errors:SetMaxLengthError',
    'pboot_validator.errors:SetMinLengthError',
    'pboot_validator.errors:StrError',
    'pboot_validator.errors:StrRegexError',
    'pboot_validator.errors:StrictBoolError',
    'pboot_validator.errors:SubclassError',
    'pboot_validator.errors:TimeError',
    'pboot_validator.errors:TupleError',
    'pboot_validator.errors:TupleLengthError',
    'pboot_validator.errors:UUIDError',
    'pboot_validator.errors:UUIDVersionError',
    'pboot_validator.errors:UrlError',
    'pboot_validator.errors:UrlExtraError',
    'pboot_validator.errors:UrlHostError',
    'pboot_validator.errors:UrlHostTldError',
    'pboot_validator.errors:UrlPortError',
    'pboot_validator.errors:UrlSchemeError',
    'pboot_validator.errors:UrlSchemePermittedError',
    'pboot_validator.errors:UrlUserInfoError',
    'pboot_validator.errors:WrongConstantError',
    'pboot_validator.main:validate_model',
    'pboot_validator.networks:stricturl',
    'pboot_validator:parse_file_as',
    'pboot_validator:parse_raw_as',
    'pboot_validator:stricturl',
    'pboot_validator.tools:parse_file_as',
    'pboot_validator.tools:parse_raw_as',
    'pboot_validator.types:ConstrainedBytes',
    'pboot_validator.types:ConstrainedDate',
    'pboot_validator.types:ConstrainedDecimal',
    'pboot_validator.types:ConstrainedFloat',
    'pboot_validator.types:ConstrainedFrozenSet',
    'pboot_validator.types:ConstrainedInt',
    'pboot_validator.types:ConstrainedList',
    'pboot_validator.types:ConstrainedSet',
    'pboot_validator.types:ConstrainedStr',
    'pboot_validator.types:JsonWrapper',
    'pboot_validator.types:NoneBytes',
    'pboot_validator.types:NoneStr',
    'pboot_validator.types:NoneStrBytes',
    'pboot_validator.types:StrBytes',
    'pboot_validator.typing:evaluate_forwardref',
    'pboot_validator.typing:AbstractSetIntStr',
    'pboot_validator.typing:AnyCallable',
    'pboot_validator.typing:AnyClassMethod',
    'pboot_validator.typing:CallableGenerator',
    'pboot_validator.typing:DictAny',
    'pboot_validator.typing:DictIntStrAny',
    'pboot_validator.typing:DictStrAny',
    'pboot_validator.typing:IntStr',
    'pboot_validator.typing:ListStr',
    'pboot_validator.typing:MappingIntStrAny',
    'pboot_validator.typing:NoArgAnyCallable',
    'pboot_validator.typing:NoneType',
    'pboot_validator.typing:ReprArgs',
    'pboot_validator.typing:SetStr',
    'pboot_validator.typing:StrPath',
    'pboot_validator.typing:TupleGenerator',
    'pboot_validator.typing:WithArgsTypes',
    'pboot_validator.typing:all_literal_values',
    'pboot_validator.typing:display_as_type',
    'pboot_validator.typing:get_all_type_hints',
    'pboot_validator.typing:get_args',
    'pboot_validator.typing:get_origin',
    'pboot_validator.typing:get_sub_types',
    'pboot_validator.typing:is_callable_type',
    'pboot_validator.typing:is_classvar',
    'pboot_validator.typing:is_finalvar',
    'pboot_validator.typing:is_literal_type',
    'pboot_validator.typing:is_namedtuple',
    'pboot_validator.typing:is_new_type',
    'pboot_validator.typing:is_none_type',
    'pboot_validator.typing:is_typeddict',
    'pboot_validator.typing:is_typeddict_special',
    'pboot_validator.typing:is_union',
    'pboot_validator.typing:new_type_supertype',
    'pboot_validator.typing:resolve_annotations',
    'pboot_validator.typing:typing_base',
    'pboot_validator.typing:update_field_forward_refs',
    'pboot_validator.typing:update_model_forward_refs',
    'pboot_validator.utils:ClassAttribute',
    'pboot_validator.utils:DUNDER_ATTRIBUTES',
    'pboot_validator.utils:PyObjectStr',
    'pboot_validator.utils:ValueItems',
    'pboot_validator.utils:almost_equal_floats',
    'pboot_validator.utils:get_discriminator_alias_and_values',
    'pboot_validator.utils:get_model',
    'pboot_validator.utils:get_unique_discriminator_alias',
    'pboot_validator.utils:in_ipython',
    'pboot_validator.utils:is_valid_identifier',
    'pboot_validator.utils:path_type',
    'pboot_validator.utils:validate_field_name',
    'pboot_validator:validate_model',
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
        if import_path == 'pboot_validator:BaseSettings':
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
