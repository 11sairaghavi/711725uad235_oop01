# Special methods: making objects feel built-in

Python's syntax is built on method calls. `len(x)` calls `x.__len__()`, `a + b` calls `a.__add__(b)`, and `for v in x` calls `x.__iter__()`. Writing these **special methods** (dunder methods) lets your objects print, compare, add, loop and clean up like Python's own types.

## __str__ and __repr__

| Method | Audience | Used by |
|---|---|---|
| `__str__` | people | `print`, `str()`, f-strings |
| `__repr__` | programmers | lists, `repr()`, `!r`, the debugger; also `str()` if there is no `__str__` |

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r})"


b = Book("Emma", "Jane Austen")
print(b)
print([b])
```

## Operators

`__add__`, `__sub__`, `__mul__`, `__truediv__` and others make operators work. Return a **new** object. Write `__rmul__` and friends so `3 * v` works as well as `v * 3`.

:::interactive{type="dsa" id="operator-dunder"}
:::

```python trace
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)


v = Vector(1, 2)
w = Vector(3, 4)
total = v + w
```

## Equality, hashing and ordering

- `__eq__` defines `==`. Return `NotImplemented` for unknown types.
- Writing `__eq__` turns off hashing: add `__hash__` built from the same values if objects must go in sets or be dictionary keys.
- `__lt__` is enough for `sorted`, `min` and `max`; `@functools.total_ordering` fills in the other comparisons.

```python
class Money:
    def __init__(self, rupees):
        self.rupees = rupees

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.rupees == other.rupees

    def __hash__(self):
        return hash(self.rupees)

    def __lt__(self, other):
        return self.rupees < other.rupees

    def __repr__(self):
        return f"Money({self.rupees})"


wallet = [Money(50), Money(20), Money(50)]
print(sorted(wallet), len(set(wallet)), Money(1) == 1)
```

## Containers and iterators

`__len__`, `__getitem__`, `__contains__` and `__iter__` make a class behave like a collection. An **iterator** has `__iter__` (returning itself) and `__next__` (returning the next value or raising `StopIteration`).

:::interactive{type="dsa" id="iterator-protocol"}
:::

```python
class Squares:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        for i in range(1, self.n + 1):
            yield i * i


print(list(Squares(4)), sum(Squares(3)))
```

A generator `__iter__` like this one creates a fresh iterator for each loop, so the object can be looped over many times.

## Callable objects and context managers

- `__call__` lets you call an object like a function, and it keeps state between calls.
- `__enter__` and `__exit__` make an object work with `with`; `__exit__` runs even when an error happens.

```python
class Indent:
    level = 0

    def __enter__(self):
        Indent.level += 1
        return self

    def __exit__(self, exc_type, exc, tb):
        Indent.level -= 1
        return False

    def __call__(self, text):
        print("    " * Indent.level + text)


say = Indent()
say("top")
with say:
    say("inside")
    with say:
        say("deeper")
say("top again")
```

## Going further: a linked list

Build a linked list from `Node` objects, with `append`, `__len__`, `__iter__` (a generator), `__contains__` and `__repr__`. It shows how much of Python's syntax a class can support.

:::interactive{type="dsa" id="linked-list-append"}
:::
