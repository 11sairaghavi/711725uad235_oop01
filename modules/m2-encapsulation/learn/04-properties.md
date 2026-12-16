## Properties

A **property** looks like an attribute from outside but runs a method. With a **setter**, every assignment can be checked, including the one in `__init__`.

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius            # goes through the setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value


t = Temperature(25)
print(t.celsius)
try:
    t.celsius = -300
except ValueError:
    print("refused; still", t.celsius)
```

:::interactive{type="dsa" id="property-setter"}
:::

A property **without** a setter is read-only, which is ideal for values calculated from others, such as `diameter` from `radius`.
