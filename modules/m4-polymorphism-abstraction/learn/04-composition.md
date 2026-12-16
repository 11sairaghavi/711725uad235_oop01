## Composition: has-a

**Composition** builds an object from other objects: a `Car` **has an** `Engine`. The car stores the engine in an attribute and **delegates** work to it.

```python
class Engine:
    def start(self):
        return "engine on"


class Car:
    def __init__(self, brand):
        self.brand = brand
        self.engine = Engine()         # the car has an engine

    def start(self):
        return f"{self.brand}: {self.engine.start()}"   # delegate


print(Car("Tata").start())
```

:::interactive{type="dsa" id="composition-delegation"}
:::

Because the car only calls `self.engine.start()`, any object with a `start()` method can be its engine: an `ElectricMotor` works without inheriting from `Engine`.
