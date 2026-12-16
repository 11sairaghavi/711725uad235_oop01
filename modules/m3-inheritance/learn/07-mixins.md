## Mixins

A **mixin** is a small class that adds **one ability** and is meant to be combined with other classes through multiple inheritance. It has no `__init__` of its own and is not used alone.

```python
import json


class JsonMixin:
    def to_json(self):
        return json.dumps(vars(self))


class Point(JsonMixin):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Student(JsonMixin):
    def __init__(self, name):
        self.name = name


print(Point(1, 2).to_json())
print(Student("Asha").to_json())
```

When a class has a real parent too, list the mixin **first**: `class Student(JsonMixin, Person):`.

`type(self).__name__` gives the name of the object's class, which is handy inside a mixin because the mixin does not know which class it will join.
