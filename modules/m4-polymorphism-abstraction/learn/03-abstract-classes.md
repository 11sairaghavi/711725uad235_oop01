## Abstract classes

An **abstract class** describes what every child must be able to do, without saying how. It cannot be created itself. Inherit from `ABC` and mark the required methods with `@abstractmethod`:

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

    def describe(self):                  # ordinary methods are allowed
        return f"area {self.area()}"


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


print(Square(4).describe())
try:
    Shape()
except TypeError:
    print("Shape cannot be created")
```

:::interactive{type="dsa" id="abstract-check"}
:::

The benefit: a child that forgets `area` fails **when it is created**, with a clear message, instead of crashing much later. This is **abstraction**: the parent states *what*, each child decides *how*.
