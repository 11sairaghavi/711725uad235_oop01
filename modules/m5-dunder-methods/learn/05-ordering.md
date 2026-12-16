## Ordering: __lt__ and total_ordering

`sorted`, `min` and `max` compare objects with `<`, which calls `__lt__`. One method is enough for sorting:

```python
from functools import total_ordering


@total_ordering
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __eq__(self, other):
        return self.marks == other.marks

    def __lt__(self, other):
        return self.marks < other.marks

    def __repr__(self):
        return self.name


group = [Student("Asha", 91), Student("Ravi", 78), Student("Meena", 85)]
print(sorted(group), max(group))
print(Student("A", 50) >= Student("B", 60))
```

`@total_ordering` writes `<=`, `>` and `>=` from your `__eq__` and `__lt__`. To sort just once by a field, `sorted(group, key=lambda s: s.marks)` is often simpler.
