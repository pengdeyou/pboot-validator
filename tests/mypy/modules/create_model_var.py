from typing import Any

from pboot_web.typing import Self

from pboot_web.validator import BaseModel, create_model


class Model(BaseModel):
    a: int


SubModel = create_model('SubModel', __base__=Model)


class Main(BaseModel):
    sub: SubModel


# This only crashes in parallel mode (see https://github.com/python/mypy/issues/21472):
def dyn_model() -> type[BaseModel]:
    Inner = create_model("Inner", __base__=BaseModel, value=(int, ...))

    class Outer(Inner):
        pass

    return Outer


class ClassmethodModel(BaseModel):
    @classmethod
    def composite(cls) -> type[Self]:
        # Ensures the mypy plugin defers to the `create_model()` overload:
        model = create_model(cls.__name__, __base__=cls)
        return model
