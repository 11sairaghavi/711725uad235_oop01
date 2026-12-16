## Syntax is method calls

Methods whose names start and end with two underscores are **special methods** ("dunder" methods). You rarely call them yourself: Python calls them for you when you use its syntax.

| You write | Python calls |
|---|---|
| `print(x)`, `str(x)` | `x.__str__()` |
| `repr(x)` | `x.__repr__()` |
| `len(x)` | `x.__len__()` |
| `a + b` | `a.__add__(b)` |
| `a == b` | `a.__eq__(b)` |
| `a < b` | `a.__lt__(b)` |
| `x[i]` | `x.__getitem__(i)` |
| `item in x` | `x.__contains__(item)` |
| `for v in x` | `x.__iter__()` |
| `x()` | `x.__call__()` |
| `with x:` | `x.__enter__()`, then `x.__exit__(...)` |

Writing these methods makes your objects work like Python's own types.
