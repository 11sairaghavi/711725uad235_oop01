## Operators

`v + w` runs `v.__add__(w)`. Return a **new** object and leave both operands unchanged.

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, number):
        return Vector(self.x * number, self.y * number)

    def __rmul__(self, number):          # for 3 * v
        return self * number

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v = Vector(1, 2)
print(v + Vector(3, 4))
print(v * 3, 3 * v)
```

:::interactive{type="dsa" id="operator-dunder"}
:::

`3 * v` first tries `int.__mul__(3, v)`, which does not know vectors. Python then tries `v.__rmul__(3)`, the "reflected" version.
