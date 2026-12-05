import dataclasses

import pboot_validator


def dataclass_decorators(include_identity: bool = False, include_combined: bool = True):
    """A helper to parameterize a test with the Pydantic and stdlib dataclass decorator."""

    decorators = [pboot_validator.dataclasses.dataclass, dataclasses.dataclass]
    ids = ['pboot_validator', 'stdlib']

    if include_combined:

        def combined_decorator(cls):
            """
            Should be equivalent to:
            @pboot_validator.dataclasses.dataclass
            @dataclasses.dataclass
            """
            return pboot_validator.dataclasses.dataclass(dataclasses.dataclass(cls))

        decorators.append(combined_decorator)
        ids.append('combined')

    if include_identity:

        def identity_decorator(cls):
            return cls

        decorators.append(identity_decorator)
        ids.append('identity')

    return {'argvalues': decorators, 'ids': ids}
