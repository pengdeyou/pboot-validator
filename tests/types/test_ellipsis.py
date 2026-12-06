from types import EllipsisType

import pytest
from pboot_core import PbootSerializationError, PbootSerializationUnexpectedValue

from pboot.validator import TypeAdapter


def test_ellipsis_literal() -> None:
    ta = TypeAdapter(EllipsisType)

    assert ta.validate_python(...) is ...
    assert ta.dump_python(...) is ...

    with pytest.raises(PbootSerializationUnexpectedValue):
        ta.dump_python(1)

    with pytest.raises(
        PbootSerializationError, match="Error serializing to JSON: 'Ellipsis' can't be serialized to JSON"
    ):
        ta.dump_json(...)
