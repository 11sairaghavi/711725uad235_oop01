## Going further: descriptors

A **descriptor** is an object stored as a class attribute that has `__get__` and/or `__set__`. When you read or assign that attribute on an object, Python calls those methods. `property`, `classmethod` and `staticmethod` are all descriptors.

```python
class Upper:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, obj, objtype=None):
        return getattr(obj, self.name)

    def __set__(self, obj, value):
        setattr(obj, self.name, value.upper())


class Ticket:
    code = Upper()

    def __init__(self, code):
        self.code = code


t = Ticket("ab12")
print(t.code)
```

One descriptor class can guard many attributes in many classes, where a property would have to be written again each time.
