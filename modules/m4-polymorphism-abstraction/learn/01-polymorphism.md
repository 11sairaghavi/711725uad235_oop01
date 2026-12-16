## Polymorphism: one call, many behaviours

**Polymorphism** (Greek for "many forms") means the same method call does different things depending on the object. The calling code does not need to know the object's class.

```python
class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


for shape in [Square(2), Circle(1)]:
    print(type(shape).__name__, shape.area())
```

:::interactive{type="dsa" id="polymorphic-calls"}
:::

Without polymorphism the loop would need `if isinstance(shape, Square): ... elif ...`, and every new shape would mean editing it.
