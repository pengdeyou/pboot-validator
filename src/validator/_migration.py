import sys
from collections.abc import Callable
from typing import Any

from validator.warnings import PydanticDeprecatedSince20

from .version import version_short

MOVED_IN_V2 = {
    'validator.utils:version_info': 'validator.version:version_info',
    'validator.error_wrappers:ValidationError': 'validator:ValidationError',
    'validator.utils:to_camel': 'validator.alias_generators:to_pascal',
    'validator.utils:to_lower_camel': 'validator.alias_generators:to_camel',
    'validator:PyObject': 'validator.types:ImportString',
    'validator.types:PyObject': 'validator.types:ImportString',
    'validator.generics:GenericModel': 'validator.BaseModel',
}

DEPRECATED_MOVED_IN_V2 = {
    'validator.tools:schema_of': 'validator.deprecated.tools:schema_of',
    'validator.tools:parse_obj_as': 'validator.deprecated.tools:parse_obj_as',
    'validator.tools:schema_json_of': 'validator.deprecated.tools:schema_json_of',
    'validator.json:pydantic_encoder': 'validator.deprecated.json:pydantic_encoder',
    'validator:validate_arguments': 'validator.deprecated.decorator:validate_arguments',
    'validator.json:custom_pydantic_encoder': 'validator.deprecated.json:custom_pydantic_encoder',
    'validator.json:timedelta_isoformat': 'validator.deprecated.json:timedelta_isoformat',
    'validator.decorator:validate_arguments': 'validator.deprecated.decorator:validate_arguments',
    'validator.class_validators:validator': 'validator.deprecated.class_validators:validator',
    'validator.class_validators:root_validator': 'validator.deprecated.class_validators:root_validator',
    'validator.config:BaseConfig': 'validator.deprecated.config:BaseConfig',
    'validator.config:Extra': 'validator.deprecated.config:Extra',
}

REDIRECT_TO_V1 = {
    f'validator.utils:{obj}': f'validator.v1.utils:{obj}'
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
    'validator:ConstrainedBytes',
    'validator:ConstrainedDate',
    'validator:ConstrainedDecimal',
    'validator:ConstrainedFloat',
    'validator:ConstrainedFrozenSet',
    'validator:ConstrainedInt',
    'validator:ConstrainedList',
    'validator:ConstrainedSet',
    'validator:ConstrainedStr',
    'validator:JsonWrapper',
    'validator:NoneBytes',
    'validator:NoneStr',
    'validator:NoneStrBytes',
    'validator:Protocol',
    'validator:Required',
    'validator:StrBytes',
    'validator:compiled',
    'validator.config:get_config',
    'validator.config:inherit_config',
    'validator.config:prepare_config',
    'validator:create_model_from_namedtuple',
    'validator:create_model_from_typeddict',
    'validator.dataclasses:create_pydantic_model_from_dataclass',
    'validator.dataclasses:make_dataclass_validator',
    'validator.dataclasses:set_validation',
    'validator.datetime_parse:parse_date',
    'validator.datetime_parse:parse_time',
    'validator.datetime_parse:parse_datetime',
    'validator.datetime_parse:parse_duration',
    'validator.error_wrappers:ErrorWrapper',
    'validator.errors:AnyStrMaxLengthError',
    'validator.errors:AnyStrMinLengthError',
    'validator.errors:ArbitraryTypeError',
    'validator.errors:BoolError',
    'validator.errors:BytesError',
    'validator.errors:CallableError',
    'validator.errors:ClassError',
    'validator.errors:ColorError',
    'validator.errors:ConfigError',
    'validator.errors:DataclassTypeError',
    'validator.errors:DateError',
    'validator.errors:DateNotInTheFutureError',
    'validator.errors:DateNotInThePastError',
    'validator.errors:DateTimeError',
    'validator.errors:DecimalError',
    'validator.errors:DecimalIsNotFiniteError',
    'validator.errors:DecimalMaxDigitsError',
    'validator.errors:DecimalMaxPlacesError',
    'validator.errors:DecimalWholeDigitsError',
    'validator.errors:DictError',
    'validator.errors:DurationError',
    'validator.errors:EmailError',
    'validator.errors:EnumError',
    'validator.errors:EnumMemberError',
    'validator.errors:ExtraError',
    'validator.errors:FloatError',
    'validator.errors:FrozenSetError',
    'validator.errors:FrozenSetMaxLengthError',
    'validator.errors:FrozenSetMinLengthError',
    'validator.errors:HashableError',
    'validator.errors:IPv4AddressError',
    'validator.errors:IPv4InterfaceError',
    'validator.errors:IPv4NetworkError',
    'validator.errors:IPv6AddressError',
    'validator.errors:IPv6InterfaceError',
    'validator.errors:IPv6NetworkError',
    'validator.errors:IPvAnyAddressError',
    'validator.errors:IPvAnyInterfaceError',
    'validator.errors:IPvAnyNetworkError',
    'validator.errors:IntEnumError',
    'validator.errors:IntegerError',
    'validator.errors:InvalidByteSize',
    'validator.errors:InvalidByteSizeUnit',
    'validator.errors:InvalidDiscriminator',
    'validator.errors:InvalidLengthForBrand',
    'validator.errors:JsonError',
    'validator.errors:JsonTypeError',
    'validator.errors:ListError',
    'validator.errors:ListMaxLengthError',
    'validator.errors:ListMinLengthError',
    'validator.errors:ListUniqueItemsError',
    'validator.errors:LuhnValidationError',
    'validator.errors:MissingDiscriminator',
    'validator.errors:MissingError',
    'validator.errors:NoneIsAllowedError',
    'validator.errors:NoneIsNotAllowedError',
    'validator.errors:NotDigitError',
    'validator.errors:NotNoneError',
    'validator.errors:NumberNotGeError',
    'validator.errors:NumberNotGtError',
    'validator.errors:NumberNotLeError',
    'validator.errors:NumberNotLtError',
    'validator.errors:NumberNotMultipleError',
    'validator.errors:PathError',
    'validator.errors:PathNotADirectoryError',
    'validator.errors:PathNotAFileError',
    'validator.errors:PathNotExistsError',
    'validator.errors:PatternError',
    'validator.errors:PyObjectError',
    'validator.errors:PydanticTypeError',
    'validator.errors:PydanticValueError',
    'validator.errors:SequenceError',
    'validator.errors:SetError',
    'validator.errors:SetMaxLengthError',
    'validator.errors:SetMinLengthError',
    'validator.errors:StrError',
    'validator.errors:StrRegexError',
    'validator.errors:StrictBoolError',
    'validator.errors:SubclassError',
    'validator.errors:TimeError',
    'validator.errors:TupleError',
    'validator.errors:TupleLengthError',
    'validator.errors:UUIDError',
    'validator.errors:UUIDVersionError',
    'validator.errors:UrlError',
    'validator.errors:UrlExtraError',
    'validator.errors:UrlHostError',
    'validator.errors:UrlHostTldError',
    'validator.errors:UrlPortError',
    'validator.errors:UrlSchemeError',
    'validator.errors:UrlSchemePermittedError',
    'validator.errors:UrlUserInfoError',
    'validator.errors:WrongConstantError',
    'validator.main:validate_model',
    'validator.networks:stricturl',
    'validator:parse_file_as',
    'validator:parse_raw_as',
    'validator:stricturl',
    'validator.tools:parse_file_as',
    'validator.tools:parse_raw_as',
    'validator.types:ConstrainedBytes',
    'validator.types:ConstrainedDate',
    'validator.types:ConstrainedDecimal',
    'validator.types:ConstrainedFloat',
    'validator.types:ConstrainedFrozenSet',
    'validator.types:ConstrainedInt',
    'validator.types:ConstrainedList',
    'validator.types:ConstrainedSet',
    'validator.types:ConstrainedStr',
    'validator.types:JsonWrapper',
    'validator.types:NoneBytes',
    'validator.types:NoneStr',
    'validator.types:NoneStrBytes',
    'validator.types:StrBytes',
    'validator.typing:evaluate_forwardref',
    'validator.typing:AbstractSetIntStr',
    'validator.typing:AnyCallable',
    'validator.typing:AnyClassMethod',
    'validator.typing:CallableGenerator',
    'validator.typing:DictAny',
    'validator.typing:DictIntStrAny',
    'validator.typing:DictStrAny',
    'validator.typing:IntStr',
    'validator.typing:ListStr',
    'validator.typing:MappingIntStrAny',
    'validator.typing:NoArgAnyCallable',
    'validator.typing:NoneType',
    'validator.typing:ReprArgs',
    'validator.typing:SetStr',
    'validator.typing:StrPath',
    'validator.typing:TupleGenerator',
    'validator.typing:WithArgsTypes',
    'validator.typing:all_literal_values',
    'validator.typing:display_as_type',
    'validator.typing:get_all_type_hints',
    'validator.typing:get_args',
    'validator.typing:get_origin',
    'validator.typing:get_sub_types',
    'validator.typing:is_callable_type',
    'validator.typing:is_classvar',
    'validator.typing:is_finalvar',
    'validator.typing:is_literal_type',
    'validator.typing:is_namedtuple',
    'validator.typing:is_new_type',
    'validator.typing:is_none_type',
    'validator.typing:is_typeddict',
    'validator.typing:is_typeddict_special',
    'validator.typing:is_union',
    'validator.typing:new_type_supertype',
    'validator.typing:resolve_annotations',
    'validator.typing:typing_base',
    'validator.typing:update_field_forward_refs',
    'validator.typing:update_model_forward_refs',
    'validator.utils:ClassAttribute',
    'validator.utils:DUNDER_ATTRIBUTES',
    'validator.utils:PyObjectStr',
    'validator.utils:ValueItems',
    'validator.utils:almost_equal_floats',
    'validator.utils:get_discriminator_alias_and_values',
    'validator.utils:get_model',
    'validator.utils:get_unique_discriminator_alias',
    'validator.utils:in_ipython',
    'validator.utils:is_valid_identifier',
    'validator.utils:path_type',
    'validator.utils:validate_field_name',
    'validator:validate_model',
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
        if import_path == 'validator:BaseSettings':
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
