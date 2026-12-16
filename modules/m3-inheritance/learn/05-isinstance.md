## isinstance and issubclass

- `isinstance(obj, Class)`: is this object a `Class`, **or a child of it**?
- `issubclass(Child, Parent)`: does this class inherit from that one?

```python
class Vehicle:
    pass


class Car(Vehicle):
    pass


c = Car()
print(isinstance(c, Car), isinstance(c, Vehicle))
print(type(c) == Vehicle)
print(issubclass(Car, Vehicle), issubclass(Car, object))
```

`isinstance` respects inheritance; `type(c) == Vehicle` does not. Prefer `isinstance`, and better still, prefer calling a method and letting each class answer for itself (module 4).
