# pboot-validator

pboot 的校验层：模型、字段、校验器、序列化、JSON Schema 生成、泛型、判别联合、dataclass 支持都在这里。
导入包是 `pboot.validator`，pboot-web 的类型驱动路由、请求校验与 OpenAPI 文档都构建在它之上。

```python
from pboot.validator import BaseModel, Field

class Item(BaseModel):
    name: str = Field(min_length=2)
    qty: int = Field(gt=0)

print(Item(name="widget", qty=3).model_dump_json())
```

## 分层

Python 层是本包自己的代码：模型构建、schema 生成、序列化管线、公开 API、v1 兼容层。
真正跑校验的编译产物在 `pboot.validator.core`（Rust，随 `pboot-validator-core` 发行），
两者通过固定版本的二进制接口通信，接口对齐由本包负责。

这样切分的好处是：语义与编译后的校验器是稳定的，而 Python 层——也就是 pboot 真正花时间的地方——
可以按 pboot 的性能预算改：`model_fields` 的导入期构造成本、`TypeAdapter` 重建、
`json_schema` 缓存、`model_rebuild` 路径，全部是这里的 Python 代码。

## 命名

- 导入包是 `pboot.validator`：内部导入、`__module__`、懒加载 `__getattr__` 映射、mypy 插件路径、
  插件入口点组（`validator`）、v1 迁移层的目标名，全部指向这个包。
- `VERSION` 是 `2.0.0`。
- `_COMPATIBLE_PYDANTIC_CORE_VERSION` 记录本包与 `pboot.validator.core` 二进制接口对应的版本。

## 测试

```bash
pytest tests -q
```

测试覆盖模型、类型、校验器、序列化、JSON Schema、泛型、dataclass 与 v1 兼容层；
需要额外依赖时用 `pytest-mock`、`dirty-equals`、`jsonschema`、`email-validator`、`tzdata`。

## 许可证

MIT。见 [LICENSE](LICENSE)。