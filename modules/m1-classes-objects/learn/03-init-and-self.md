## __init__ and self

`__init__` (say "dunder init": **d**ouble **under**score) runs automatically each time an object is built. Its job is to give the new object its starting attributes.

`self` is the new object itself. `self.name = name` means "store `name` on this object".

:::interactive{type="dsa" id="init-self"}
:::

Press **Visualize** to see the object and its attributes in memory as each line runs:

```python trace
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


asha = Student("Asha", 91)
ravi = Student("Ravi", 78)
```

You never pass `self` yourself: Python fills it in.
