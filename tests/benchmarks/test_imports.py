import pytest


@pytest.mark.benchmark
def test_import_basemodel(benchmark) -> None:
    @benchmark
    def run():
        from validator import BaseModel

        assert BaseModel


@pytest.mark.benchmark
def test_import_field(benchmark) -> None:
    @benchmark
    def run():
        from validator import Field

        assert Field
