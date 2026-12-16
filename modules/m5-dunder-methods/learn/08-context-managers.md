## Context managers

`with` guarantees clean-up. It calls `__enter__` at the start, gives its return value to the name after `as`, and calls `__exit__` at the end, **even if an error happens**.

```python
class Timer:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print("start", self.name)
        return self

    def __exit__(self, exc_type, exc, tb):
        print("stop", self.name)
        return False          # do not hide errors


with Timer("load") as t:
    print("working on", t.name)
```

`open()` returns a context manager, so `with open(...) as f:` always closes the file. If `__exit__` returns `True`, the error is swallowed; return `False` unless that is really what you want.

**`__call__`** makes an object callable like a function: `double(5)` runs `double.__call__(5)`. Unlike a function, the object can remember things between calls.
