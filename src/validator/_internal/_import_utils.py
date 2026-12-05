from functools import cache
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from validator import BaseModel
    from validator.fields import FieldInfo


@cache
def import_cached_base_model() -> type['BaseModel']:
    from validator import BaseModel

    return BaseModel


@cache
def import_cached_field_info() -> type['FieldInfo']:
    from validator.fields import FieldInfo

    return FieldInfo
