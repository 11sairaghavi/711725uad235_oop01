## Inheritance: the is-a test

**Inheritance** lets a new class (the *child*, or subclass) reuse an existing one (the *parent*, or base class). The child gets every attribute and method of the parent, and can add or change some.

Use it only when the child **is a** kind of the parent:

| Pair | Sentence | Inheritance? |
|---|---|---|
| `Dog`, `Animal` | a dog **is an** animal | yes |
| `Manager`, `Employee` | a manager **is an** employee | yes |
| `Car`, `Engine` | a car **has an** engine | no: composition (module 4) |
| `Library`, `Book` | a library **has** books | no: composition |

```mermaid
flowchart BT
    Dog --> Animal
    Cat --> Animal
    Animal --> object
```

The diagram shows `Dog` and `Cat` both inheriting from `Animal`, which inherits from `object`, the parent of every Python class. Arrows point from child to parent.
