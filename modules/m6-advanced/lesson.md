# Advanced OOP: dataclasses, enums, exceptions and design

The last module covers the tools professional Python code uses every day and the design ideas that tie the course together.

## Dataclasses

`@dataclass` writes `__init__`, `__repr__` and `__eq__` from annotated fields.

```python
from dataclasses import dataclass, field


@dataclass
class Order:
    customer: str
    items: list = field(default_factory=list)
    paid: bool = False

    def total(self):
        return sum(price for _, price in self.items)


o = Order("Asha")
o.items.append(("pen", 20))
o.items.append(("book", 250))
print(o)
print(o.total())
```

:::interactive{type="dsa" id="dataclass-writes"}
:::

| Option | Effect |
|---|---|
| `field(default_factory=list)` | a fresh list for each object |
| `frozen=True` | read-only and hashable |
| `order=True` | `<` and friends, comparing fields in order |
| `slots=True` | uses `__slots__` |

## Enums

An `Enum` is a fixed set of named values with `.name` and `.value`, looked up with `Light("red")` or `Light["RED"]`. Enums can have methods.

:::interactive{type="dsa" id="enum-cycle"}
:::

## Exception hierarchies

Your own exceptions are classes that inherit from `Exception`. Give a program one base error with specific children; callers catch exactly what they can handle, most specific first.

:::interactive{type="dsa" id="exception-bubbles"}
:::

```python trace
class LibraryError(Exception):
    pass


class NotAvailableError(LibraryError):
    pass


def lend(title):
    raise NotAvailableError(title + " is not available")


try:
    lend("Emma")
except LibraryError as error:
    message = str(error)
```

## __slots__

`__slots__ = ("x", "y")` gives objects fixed attribute places instead of a dictionary: less memory, and typos in attribute names raise errors. You cannot add new attributes later.

## Design patterns and principles

**Strategy** keeps each interchangeable behaviour in its own class and lets the main object hold one, swappable at run time.

:::interactive{type="dsa" id="strategy-swap"}
:::

| Principle | Meaning |
|---|---|
| Single responsibility | one class, one job |
| Open/closed | extend with new classes; do not edit working ones |
| Liskov substitution | a child must work wherever its parent does |
| Composition over inheritance | prefer has-a unless it truly is-a |

## The whole course in one table

| Idea | Tool |
|---|---|
| bundle data and behaviour | `class`, `__init__`, `self` |
| protect data | `_name`, `@property` |
| reuse | inheritance, `super()` |
| one call, many behaviours | polymorphism, duck typing |
| say what, not how | `ABC`, `@abstractmethod` |
| build from parts | composition |
| feel built-in | `__repr__`, `__eq__`, `__len__`, `__iter__`, `__enter__` |
| less boilerplate | `@dataclass`, `Enum` |
| fail clearly | exception classes |

## Going further

- **Descriptors** (`__get__`, `__set__`, `__set_name__`) are the mechanism behind `property`.
- **`__init_subclass__`** lets a parent react whenever a child class is defined, which is ideal for plugin registries.
