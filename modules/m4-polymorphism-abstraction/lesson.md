# Polymorphism, abstraction and composition

This module is about writing code that works with **many kinds of object** without checking which kind it has, and about choosing how classes relate to one another.

## Polymorphism

The same call, `shape.area()`, runs a different method for each class. A loop over mixed shapes needs no `if` chain, and a new shape class needs no change to the loop.

```python
class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height / 2


shapes = [Square(3), Triangle(4, 3)]
print(sum(shape.area() for shape in shapes))
```

:::interactive{type="dsa" id="polymorphic-calls"}
:::

Polymorphism comes in two forms in Python:

- **through inheritance**: children override a parent's method;
- **through duck typing**: unrelated classes simply provide the same method.

## Duck typing

Python only checks that a method exists when it is called. "If it quacks like a duck, treat it as a duck." Python's own `len`, `for` and `with` work this way.

## Abstract classes

An abstract class (`ABC` with `@abstractmethod`) lists methods every child must write. Neither it nor an incomplete child can be created: Python raises `TypeError`.

:::interactive{type="dsa" id="abstract-check"}
:::

```python trace
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

    def describe(self):
        return f"area {self.area()}"


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


text = Square(4).describe()
```

## Composition and delegation

Composition means an object **has** other objects in its attributes and passes work on to them (delegation).

:::interactive{type="dsa" id="composition-delegation"}
:::

```python
class Engine:
    def __init__(self):
        self.running = False

    def start(self):
        self.running = True
        return "engine on"


class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

    def start(self):
        return f"{self.brand}: {self.engine.start()}"


car = Car("Tata", Engine())
print(car.start(), car.engine.running)
```

## Choosing between them

| | Inheritance | Composition |
|---|---|---|
| Relationship | is-a | has-a |
| Gets | every method of the parent | only what you choose to pass on |
| Can change at run time | no | yes: swap the part |
| Coupling | tight: parent changes affect children | loose |

:::callout{type="tip" title="Favour composition"}
Reach for composition first. Use inheritance when the child really is a kind of the parent and should work everywhere the parent does.
:::

## Going further: Protocols

`typing.Protocol` writes down duck typing: a class matches a protocol by having its methods, without inheriting from it. Type checkers use it to catch mistakes before the program runs.
