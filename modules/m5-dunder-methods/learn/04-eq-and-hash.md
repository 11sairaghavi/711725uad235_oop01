## __eq__ and __hash__

By default `==` means "the same object". `__eq__` changes that. Return `NotImplemented` (not `False`) for types you do not understand, so Python can ask the other object.

Sets and dictionary keys use a **hash**: a number that equal objects must share. Defining `__eq__` switches off the default `__hash__`, so you must write one too, based on the same values:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))


print(Point(1, 2) == Point(1, 2))
print(len({Point(1, 2), Point(1, 2), Point(3, 4)}))
```

:::callout{type="warning" title="Hash only what does not change"}
If an object's hash changes while it is in a set, the set can no longer find it. Hash objects whose values stay fixed, such as frozen dataclasses (module 6).
:::
