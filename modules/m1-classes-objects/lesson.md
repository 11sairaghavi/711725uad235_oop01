# Classes and objects

Object-oriented programming (OOP) organises a program around **objects**: bundles of data together with the code that works on that data. This module covers the core: classes, objects, `__init__`, `self`, attributes, methods, and how names refer to objects in memory.

## Why classes?

Keeping related data in separate lists works for small programs, but the lists can drift out of step and the functions that use them end up scattered. A class keeps each student's data, and the code that works on it, together in one object:

- **attributes** are the data an object holds;
- **methods** are the things it can do.

Python's own values are objects too: `"hi".upper()` calls a method of a string object.

## A class and its objects

A **class** is a blueprint; an **object** (an *instance*) is one thing built from it.

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def describe(self):
        return f"{self.name} scored {self.marks}"


asha = Student("Asha", 91)
ravi = Student("Ravi", 78)
asha.marks = 95
print(asha.describe())
print(ravi.describe())
```

:::interactive{type="dsa" id="blueprint-objects"}
:::

## __init__ and self

`__init__` runs automatically each time an object is built. `self` is the new object, so `self.name = name` stores the name **on that object**.

:::interactive{type="dsa" id="init-self"}
:::

```python trace
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


asha = Student("Asha", 91)
ravi = Student("Ravi", 78)
```

## Methods

A method is a function inside a class whose first parameter is `self`. `c.increment()` is the same as `Counter.increment(c)`.

```python
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1


c = Counter()
c.increment()
c.increment()
Counter.increment(c)
print(c.count)
```

:::callout{type="warning" title="Two common mistakes"}
Leaving out `self` in `def increment():` gives a `TypeError` when the method is called. Writing `count += 1` instead of `self.count += 1` does not touch the object.
:::

## Names point to objects

`b = a` makes a second name for the **same** object. `is` checks for the same object; `==` checks for equality, which for your own classes means the same object until module 5 teaches it otherwise.

:::interactive{type="dsa" id="aliasing"}
:::

```python trace
class Wallet:
    def __init__(self, money):
        self.money = money


a = Wallet(100)
b = a
b.money = 50
c = Wallet(50)
print(a.money, a is b, b is c, b == c)
```

## The four pillars

The rest of the course builds on this base:

| Pillar | Idea | Module |
|---|---|---|
| Encapsulation | an object protects its own data | 2 |
| Inheritance | a new class reuses an existing one | 3 |
| Polymorphism | one call, many behaviours | 4 |
| Abstraction | say *what* must be done, not *how* | 4 |

## Going further: where attributes live

Each object keeps its attributes in a dictionary, `vars(obj)`. You can add attributes at any time, but creating them all in `__init__` keeps a class easy to read.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Point(2, 3)
p.label = "start"
print(vars(p))
```
