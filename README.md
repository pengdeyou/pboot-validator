# pboot-validator

The validation layer that ships with [pboot-web](https://gitee.com/pboot-org/pboot).

It is a fork of **Pydantic 2.14.4** (MIT, Pydantic Services Inc.) with the import
package moved under the `pboot-web` namespace, as `pboot_web.validator`. Models, fields, validators, serialisers,
JSON Schema generation, generics, discriminated unions, dataclasses, the v1
compatibility shim — all of it is upstream code, unchanged apart from the rename.

```python
from pboot_web.validator import BaseModel, Field

class Item(BaseModel):
    name: str = Field(min_length=2)
    qty: int = Field(gt=0)

print(Item(name="widget", qty=3).model_dump_json())
```

## Why a fork

pboot-web's public API *is* pydantic's: every signature, every `Field(...)`, every
validator decorator passes straight through. Depending on pydantic means pboot-web's
type system moves on someone else's schedule, and it means the one thing pboot-web
cannot optimise — how a model is built and validated — belongs to a package it
does not control.

Owning the Python layer means the next rounds can attack what pboot-web actually
spends time on: `model_fields` construction at import time, `TypeAdapter`
rebuilds, `json_schema` caching, the `model_rebuild` path. Those are all Python
code in this package.

## What is and is not forked

The **Rust core is not forked.** `pydantic-core` (2.50.5) is a compiled extension;
this package pins it exactly, the way upstream does, and keeps calling into it
through the same interfaces. So the split is: validation *semantics* and the
compiled validators stay upstream's Rust, while everything Python above it —
model construction, schema generation, serialisation plumbing, the public API —
is ours to change.

- The import package is `pboot_web.validator`, everywhere: internal imports,
  `__module__` values, lazy `__getattr__` map, the mypy plugin path, the plugin
  entry-point group (`validator` instead of `pydantic`), the migration
  shim's target names.
- `VERSION` is `2.0.0` — the fork's own version, not a continuation of
  upstream's 2.x line. The jump from 1.0 to 2.0 is the import path moving. `_COMPATIBLE_PYDANTIC_CORE_VERSION` still pins the
  upstream core this fork was cut against.
- Upstream's test suite came along

## Tests

```bash
pytest tests -q
```

Upstream's suite needs its own extras (`pytest-mock`, `dirty-equals`,
`jsonschema`, `email-validator`, `tzdata`); the parts that run here are the
behavioural core — models, types, validators, serialisation, JSON Schema,
generics, dataclasses, the v1 shim.

## Licence

MIT, same as upstream. See [LICENSE](LICENSE).