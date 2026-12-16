## Dataclasses

Many classes mostly hold data, and their `__init__`, `__repr__` and `__eq__` are pure routine. `@dataclass` writes them for you from the field annotations:

```python
from dataclasses import dataclass, field


@dataclass
class Student:
    name: str
    marks: int = 0
    subjects: list = field(default_factory=list)


a = Student("Asha", 91)
b = Student("Asha", 91)
a.subjects.append("Maths")
print(a)
print(a == b)
```

:::interactive{type="dsa" id="dataclass-writes"}
:::

:::callout{type="warning" title="Lists as defaults"}
`subjects: list = []` is refused with a `ValueError`: it would be the shared list trap from module 2. `field(default_factory=list)` calls `list()` for every new object.
:::

The annotations (`: str`, `: int`) are not checked when the program runs; they document the fields for readers and tools.
