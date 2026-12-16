## Methods

A **method** is a function defined inside a class. Its first parameter is always `self`, so it can read and change *this* object's attributes.

```python
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def describe(self):
        return f"count is {self.count}"


c = Counter()
c.increment()
c.increment()
print(c.describe())
```

`c.increment()` is short for `Counter.increment(c)`: Python passes the object before the dot as `self`.

:::callout{type="warning" title="Forgetting self"}
`def increment():` with no `self` fails with `TypeError` when you call `c.increment()`, because Python still passes the object. And writing `count += 1` instead of `self.count += 1` changes nothing on the object.
:::
