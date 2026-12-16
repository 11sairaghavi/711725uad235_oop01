## Iterators

A `for` loop calls `iter(x)` once, then `next()` again and again until the iterator raises `StopIteration`. An **iterator** is an object with:

- `__iter__`, which returns itself;
- `__next__`, which returns the next value or raises `StopIteration`.

:::interactive{type="dsa" id="iterator-protocol"}
:::

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


for n in Countdown(3):
    print(n)
```

A shortcut: write `__iter__` as a **generator** with `yield`, and Python builds the iterator for you. You will use that in the Going further level.
