"""Asserts that no explicit Any error is raised when using dynamic aliases (which results in constructors being synthesized as `(**kwargs: Any) -> None`)."""

from pboot_web.validator import AliasChoices, BaseModel, Field


class ModelWithAliasChoices(BaseModel):
    test_field: str = Field(default='', validation_alias=AliasChoices('choice', 'other_choice'))
# MYPY: error: Required dynamic aliases disallowed  [pydantic-alias]
