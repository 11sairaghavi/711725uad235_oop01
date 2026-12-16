## Enums

An **enum** is a fixed set of named values. It is safer than loose strings, where a typo like `"amberr"` goes unnoticed.

```python
from enum import Enum


class Size(Enum):
    SMALL = "S"
    MEDIUM = "M"
    LARGE = "L"

    def bigger(self):
        order = list(Size)
        return order[min(order.index(self) + 1, len(order) - 1)]


print(Size.SMALL, Size.SMALL.value, Size("L").name)
print(Size.SMALL.bigger(), Size.LARGE.bigger())
print([s.name for s in Size])
```

:::interactive{type="dsa" id="enum-cycle"}
:::

- `Size.SMALL.name` is `"SMALL"`; `.value` is `"S"`.
- `Size("L")` finds a member by value, and `Size["LARGE"]` by name.
- Each member exists once, so compare with `is`.
- Enums can have methods and properties like any class.
