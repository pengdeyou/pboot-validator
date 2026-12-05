import sys
from collections.abc import Callable
from typing import Any

from pboot.validator.warnings import PydanticDeprecatedSince20

from .version import version_short

MOVED_IN_V2 = {
    'pboot.validator.utils:version_info': 'pboot.validator.version:version_info',
    'pboot.validator.error_wrappers:ValidationError': 'pboot.validator:ValidationError',
    'pboot.validator.utils:to_camel': 'pboot.validator.alias_generators:to_pascal',
    'pboot.validator.utils:to_lower_camel': 'pboot.validator.alias_generators:to_camel',
    'pboot.validator:PyObject': 'pboot.validator.types:ImportString',
    'pboot.validator.types:PyObject': 'pboot.validator.types:ImportString',
    'pboot.validator.generics:GenericModel': 'pboot.validator.BaseModel',
}

DEPRECATED_MOVED_IN_V2 = {
    'pboot.validator.tools:schema_of': 'pboot.validator.deprecated.tools:schema_of',
    'pboot.validator.tools:parse_obj_as': 'pboot.validator.deprecated.tools:parse_obj_as',
    'pboot.validator.tools:schema_json_of': 'pboot.validator.deprecated.tools:schema_json_of',
    'pboot.validator.json:pydantic_encoder': 'pboot.validator.deprecated.json:pydantic_encoder',
    'pboot.validator:validate_arguments': 'pboot.validator.deprecated.decorator:validate_arguments',
    'pboot.validator.json:custom_pydantic_encoder': 'pboot.validator.deprecated.json:custom_pydantic_encoder',
    'pboot.validator.json:timedelta_isoformat': 'pboot.validator.deprecated.json:timedelta_isoformat',
    'pboot.validator.decorator:validate_arguments': 'pboot.validator.deprecated.decorator:validate_arguments',
    'pboot.validator.class_validators:validator': 'pboot.validator.deprecated.class_validators:validator',
    'pboot.validator.class_validators:root_validator': 'pboot.validator.deprecated.class_validators:root_validator',
    'pboot.validator.config:BaseConfig': 'pboot.validator.deprecated.config:BaseConfig',
    'pboot.validator.config:Extra': 'pboot.validator.deprecated.config:Extra',
}

REDIRECT_TO_V1 = {
    f'pboot.validator.utils:{obj}': f'pboot.validator.v1.utils:{obj}'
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
    'pboot.validator:ConstrainedBytes',
    'pboot.validator:ConstrainedDate',
    'pboot.validator:ConstrainedDecimal',
    'pboot.validator:ConstrainedFloat',
    'pboot.validator:ConstrainedFrozenSet',
    'pboot.validator:ConstrainedInt',
    'pboot.validator:ConstrainedList',
    'pboot.validator:ConstrainedSet',
    'pboot.validator:ConstrainedStr',
    'pboot.validator:JsonWrapper',
    'pboot.validator:NoneBytes',
    'pboot.validator:NoneStr',
    'pboot.validator:NoneStrBytes',
    'pboot.validator:Protocol',
    'pboot.validator:Required',
    'pboot.validator:StrBytes',
    'pboot.validator:compiled',
    'pboot.validator.config:get_config',
    'pboot.validator.config:inherit_config',
    'pboot.validator.config:prepare_config',
    'pboot.validator:create_model_from_namedtuple',
    'pboot.validator:create_model_from_typeddict',
    'pboot.validator.dataclasses:create_pydantic_model_from_dataclass',
    'pboot.validator.dataclasses:make_dataclass_validator',
    'pboot.validator.dataclasses:set_validation',
    'pboot.validator.datetime_parse:parse_date',
    'pboot.validator.datetime_parse:parse_time',
    'pboot.validator.datetime_parse:parse_datetime',
    'pboot.validator.datetime_parse:parse_duration',
    'pboot.validator.error_wrappers:ErrorWrapper',
    'pboot.validator.errors:AnyStrMaxLengthError',
    'pboot.validator.errors:AnyStrMinLengthError',
    'pboot.validator.errors:ArbitraryTypeError',
    'pboot.validator.errors:BoolError',
    'pboot.validator.errors:BytesError',
    'pboot.validator.errors:CallableError',
    'pboot.validator.errors:ClassError',
    'pboot.validator.errors:ColorError',
    'pboot.validator.errors:ConfigError',
    'pboot.validator.errors:DataclassTypeError',
    'pboot.validator.errors:DateError',
    'pboot.validator.errors:DateNotInTheFutureError',
    'pboot.validator.errors:DateNotInThePastError',
    'pboot.validator.errors:DateTimeError',
    'pboot.validator.errors:DecimalError',
    'pboot.validator.errors:DecimalIsNotFiniteError',
    'pboot.validator.errors:DecimalMaxDigitsError',
    'pboot.validator.errors:DecimalMaxPlacesError',
    'pboot.validator.errors:DecimalWholeDigitsError',
    'pboot.validator.errors:DictError',
    'pboot.validator.errors:DurationError',
    'pboot.validator.errors:EmailError',
    'pboot.validator.errors:EnumError',
    'pboot.validator.errors:EnumMemberError',
    'pboot.validator.errors:ExtraError',
    'pboot.validator.errors:FloatError',
    'pboot.validator.errors:FrozenSetError',
    'pboot.validator.errors:FrozenSetMaxLengthError',
    'pboot.validator.errors:FrozenSetMinLengthError',
    'pboot.validator.errors:HashableError',
    'pboot.validator.errors:IPv4AddressError',
    'pboot.validator.errors:IPv4InterfaceError',
    'pboot.validator.errors:IPv4NetworkError',
    'pboot.validator.errors:IPv6AddressError',
    'pboot.validator.errors:IPv6InterfaceError',
    'pboot.validator.errors:IPv6NetworkError',
    'pboot.validator.errors:IPvAnyAddressError',
    'pboot.validator.errors:IPvAnyInterfaceError',
    'pboot.validator.errors:IPvAnyNetworkError',
    'pboot.validator.errors:IntEnumError',
    'pboot.validator.errors:IntegerError',
    'pboot.validator.errors:InvalidByteSize',
    'pboot.validator.errors:InvalidByteSizeUnit',
    'pboot.validator.errors:InvalidDiscriminator',
    'pboot.validator.errors:InvalidLengthForBrand',
    'pboot.validator.errors:JsonError',
    'pboot.validator.errors:JsonTypeError',
    'pboot.validator.errors:ListError',
    'pboot.validator.errors:ListMaxLengthError',
    'pboot.validator.errors:ListMinLengthError',
    'pboot.validator.errors:ListUniqueItemsError',
    'pboot.validator.errors:LuhnValidationError',
    'pboot.validator.errors:MissingDiscriminator',
    'pboot.validator.errors:MissingError',
    'pboot.validator.errors:NoneIsAllowedError',
    'pboot.validator.errors:NoneIsNotAllowedError',
    'pboot.validator.errors:NotDigitError',
    'pboot.validator.errors:NotNoneError',
    'pboot.validator.errors:NumberNotGeError',
    'pboot.validator.errors:NumberNotGtError',
    'pboot.validator.errors:NumberNotLeError',
    'pboot.validator.errors:NumberNotLtError',
    'pboot.validator.errors:NumberNotMultipleError',
    'pboot.validator.errors:PathError',
    'pboot.validator.errors:PathNotADirectoryError',
    'pboot.validator.errors:PathNotAFileError',
    'pboot.validator.errors:PathNotExistsError',
    'pboot.validator.errors:PatternError',
    'pboot.validator.errors:PyObjectError',
    'pboot.validator.errors:PydanticTypeError',
    'pboot.validator.errors:PydanticValueError',
    'pboot.validator.errors:SequenceError',
    'pboot.validator.errors:SetError',
    'pboot.validator.errors:SetMaxLengthError',
    'pboot.validator.errors:SetMinLengthError',
    'pboot.validator.errors:StrError',
    'pboot.validator.errors:StrRegexError',
    'pboot.validator.errors:StrictBoolError',
    'pboot.validator.errors:SubclassError',
    'pboot.validator.errors:TimeError',
    'pboot.validator.errors:TupleError',
    'pboot.validator.errors:TupleLengthError',
    'pboot.validator.errors:UUIDError',
    'pboot.validator.errors:UUIDVersionError',
    'pboot.validator.errors:UrlError',
    'pboot.validator.errors:UrlExtraError',
    'pboot.validator.errors:UrlHostError',
    'pboot.validator.errors:UrlHostTldError',
    'pboot.validator.errors:UrlPortError',
    'pboot.validator.errors:UrlSchemeError',
    'pboot.validator.errors:UrlSchemePermittedError',
    'pboot.validator.errors:UrlUserInfoError',
    'pboot.validator.errors:WrongConstantError',
    'pboot.validator.main:validate_model',
    'pboot.validator.networks:stricturl',
    'pboot.validator:parse_file_as',
    'pboot.validator:parse_raw_as',
    'pboot.validator:stricturl',
    'pboot.validator.tools:parse_file_as',
    'pboot.validator.tools:parse_raw_as',
    'pboot.validator.types:ConstrainedBytes',
    'pboot.validator.types:ConstrainedDate',
    'pboot.validator.types:ConstrainedDecimal',
    'pboot.validator.types:ConstrainedFloat',
    'pboot.validator.types:ConstrainedFrozenSet',
    'pboot.validator.types:ConstrainedInt',
    'pboot.validator.types:ConstrainedList',
    'pboot.validator.types:ConstrainedSet',
    'pboot.validator.types:ConstrainedStr',
    'pboot.validator.types:JsonWrapper',
    'pboot.validator.types:NoneBytes',
    'pboot.validator.types:NoneStr',
    'pboot.validator.types:NoneStrBytes',
    'pboot.validator.types:StrBytes',
    'pboot.validator.typing:evaluate_forwardref',
    'pboot.validator.typing:AbstractSetIntStr',
    'pboot.validator.typing:AnyCallable',
    'pboot.validator.typing:AnyClassMethod',
    'pboot.validator.typing:CallableGenerator',
    'pboot.validator.typing:DictAny',
    'pboot.validator.typing:DictIntStrAny',
    'pboot.validator.typing:DictStrAny',
    'pboot.validator.typing:IntStr',
    'pboot.validator.typing:ListStr',
    'pboot.validator.typing:MappingIntStrAny',
    'pboot.validator.typing:NoArgAnyCallable',
    'pboot.validator.typing:NoneType',
    'pboot.validator.typing:ReprArgs',
    'pboot.validator.typing:SetStr',
    'pboot.validator.typing:StrPath',
    'pboot.validator.typing:TupleGenerator',
    'pboot.validator.typing:WithArgsTypes',
    'pboot.validator.typing:all_literal_values',
    'pboot.validator.typing:display_as_type',
    'pboot.validator.typing:get_all_type_hints',
    'pboot.validator.typing:get_args',
    'pboot.validator.typing:get_origin',
    'pboot.validator.typing:get_sub_types',
    'pboot.validator.typing:is_callable_type',
    'pboot.validator.typing:is_classvar',
    'pboot.validator.typing:is_finalvar',
    'pboot.validator.typing:is_literal_type',
    'pboot.validator.typing:is_namedtuple',
    'pboot.validator.typing:is_new_type',
    'pboot.validator.typing:is_none_type',
    'pboot.validator.typing:is_typeddict',
    'pboot.validator.typing:is_typeddict_special',
    'pboot.validator.typing:is_union',
    'pboot.validator.typing:new_type_supertype',
    'pboot.validator.typing:resolve_annotations',
    'pboot.validator.typing:typing_base',
    'pboot.validator.typing:update_field_forward_refs',
    'pboot.validator.typing:update_model_forward_refs',
    'pboot.validator.utils:ClassAttribute',
    'pboot.validator.utils:DUNDER_ATTRIBUTES',
    'pboot.validator.utils:PyObjectStr',
    'pboot.validator.utils:ValueItems',
    'pboot.validator.utils:almost_equal_floats',
    'pboot.validator.utils:get_discriminator_alias_and_values',
    'pboot.validator.utils:get_model',
    'pboot.validator.utils:get_unique_discriminator_alias',
    'pboot.validator.utils:in_ipython',
    'pboot.validator.utils:is_valid_identifier',
    'pboot.validator.utils:path_type',
    'pboot.validator.utils:validate_field_name',
    'pboot.validator:validate_model',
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
        if import_path == 'pboot.validator:BaseSettings':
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
