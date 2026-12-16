## __slots__

Normally each object keeps its attributes in its own dictionary, `__dict__`. `__slots__` replaces that dictionary with fixed places for the listed names:

```python
class Pixel:
    __slots__ = ("x", "y", "colour")

    def __init__(self, x, y, colour):
        self.x = x
        self.y = y
        self.colour = colour


p = Pixel(1, 2, "red")
p.colour = "blue"
try:
    p.size = 3
except AttributeError:
    print("only x, y and colour are allowed")
```

- **Less memory** per object, which matters when there are millions of them.
- A typo such as `p.colur = "blue"` raises an error instead of quietly creating a new attribute.
- The cost: no adding attributes later. Use `__slots__` for small, very numerous objects. `@dataclass(slots=True)` does it for dataclasses.
