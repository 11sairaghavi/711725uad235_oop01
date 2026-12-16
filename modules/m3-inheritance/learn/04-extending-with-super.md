## Override or extend?

- **Override**: replace the parent's method completely.
- **Extend**: run the parent's method with `super()`, then add to its result.

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus    # extend


print(Manager("Meena", 80000, 5000).pay())
```

Extending with `super().pay()` means that if the parent's pay rules change, managers follow automatically. Copying the parent's code would leave a second copy to keep up to date.
