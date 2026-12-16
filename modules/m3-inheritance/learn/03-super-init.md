## super().__init__

If a child writes its own `__init__`, the parent's `__init__` no longer runs by itself. Call it with `super()`, which gives you the parent's version of a method:

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)   # let the parent set up its part
        self.team_size = team_size       # then add the child's part


m = Manager("Meena", 90000, 5)
print(m.name, m.salary, m.team_size)
```

:::interactive{type="dsa" id="super-init"}
:::

Forget the `super().__init__` line and the object has no `name` or `salary`: an `AttributeError` waiting to happen.
