## __str__ and __repr__

Printing an object of your own class shows its class name and a memory address, which is useless. Two special methods fix that:

- `__str__`: friendly text for **people**. Used by `print()`, `str()` and f-strings.
- `__repr__`: exact text for **programmers**, ideally looking like the code that rebuilds the object. Used inside lists, by `repr()`, by `!r` and in the debugger.

```python
class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return f"the book {self.title}"

    def __repr__(self):
        return f"Book({self.title!r})"


b = Book("Emma")
print(b)
print([b])
print(repr(b))
```

If a class has only `__repr__`, Python uses it for `str()` too. So write `__repr__` first.
