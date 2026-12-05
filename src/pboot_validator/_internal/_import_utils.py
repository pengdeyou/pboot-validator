from functools import cache
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pboot_validator import BaseModel
    from pboot_validator.fields import FieldInfo


@cache
def import_cached_base_model() -> type['BaseModel']:
    from pboot_validator import BaseModel

    return BaseModel


@cache
def import_cached_field_info() -> type['FieldInfo']:
    from pboot_validator.fields import FieldInfo

    return FieldInfo
