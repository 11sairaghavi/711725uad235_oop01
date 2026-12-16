## frozen and order

Options passed to `@dataclass(...)`:

| Option | Effect |
|---|---|
| `frozen=True` | fields cannot be changed after creation; objects get a `__hash__`, so they can go in sets and be dictionary keys |
| `order=True` | adds `<`, `<=`, `>` and `>=`, comparing fields in order, like tuples |

```python
from dataclasses import dataclass


@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int


versions = [Version(1, 10), Version(1, 9), Version(2, 0)]
print(sorted(versions))
try:
    versions[0].major = 5
except AttributeError:
    print("frozen: create a new Version instead")
```

`Version(1, 10)` sorts after `Version(1, 9)` because 10 > 9 as numbers. Comparing the text `"1.10" < "1.9"` would get it wrong.

You can still add your own methods, class methods and `__str__` to a dataclass.
