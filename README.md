# Object-Oriented Programming in Python

A course for the KGPractica desktop app that takes learners from their first class to professional object-oriented design. Every idea is first **watched** (a step-by-step animation or a live trace of objects in memory), then **checked** with a small question, then **practised** in code with automatic tests.

| # | Module | Level | Core content | Going further |
|---|---|---|---|---|
| 1 | Classes and objects | beginner | why classes; class and object; `__init__` and `self`; methods; names pointing to objects; `is` vs `==` | `__dict__` and `vars()` |
| 2 | Attributes, encapsulation and properties | beginner | class vs instance attributes; the shared list trap; `_` and `__` names; `@property` and setters; class and static methods | an object that guards its own data |
| 3 | Inheritance | intermediate | the is-a test; overriding; `super().__init__`; extending with `super()`; `isinstance`; multi-level chains; multiple inheritance and the MRO; mixins | subclassing `list` |
| 4 | Polymorphism, abstraction and composition | intermediate | polymorphism; duck typing; `ABC` and `@abstractmethod`; composition and delegation; composition or inheritance? | `typing.Protocol` |
| 5 | Special methods | intermediate | `__str__`/`__repr__`; operators; `__eq__` and `__hash__`; `__lt__` and `total_ordering`; the container protocol; iterators; `__call__`; context managers | a linked list class |
| 6 | Advanced OOP | advanced | dataclasses (`default_factory`, `frozen`, `order`); enums with methods; exception hierarchies; `__slots__`; the Strategy pattern; four design principles | descriptors; `__init_subclass__` registries |

## How a module works

Each module is a row of **levels**. A level is a short Learn card, sometimes a story, then one task: a multiple-choice question, predict-the-output, fill-in, matching, ordering, debugging, or coding with automatic tests. Visible tests show what is expected; hidden tests check the details, such as "the child really inherits" or "the method extends with `super()` rather than copying the parent's code". The full lesson stays readable as reference.

**Animations.** 19 step-by-step animations show what happens inside Python: objects built from a blueprint, `self` during `__init__`, two names sharing one object, attribute lookup through the class, the shared list trap, property setters, method lookup up the class chain, `super().__init__`, the diamond MRO, polymorphic calls, abstract class checks, delegation, `v + w` turning into `__add__`, the iterator protocol, linked-list nodes, what `@dataclass` writes, an exception travelling up the call stack, swapping strategies and an enum cycle. 11 **live traces** let learners run lesson code and watch frames, objects and arrows in memory.

**Guided project: Campus Library.** One step per module grows a multi-file lending system: a `Book` class (1); protected data, a class method and a `Member` with a validated limit (2); `EBook` inheriting from `Book` (3); an abstract `Item` and a `Library` that holds items (4); special methods so books print and compare and the library works with `len`, `in` and `for` (5); exception classes, a frozen `Loan` dataclass and `Library.lend` (6).

**Outcome.** Design and write a small multi-file Python program as a set of cooperating classes, choosing well between inheritance and composition, and using properties, abstract classes, special methods, dataclasses and custom exceptions where they fit. The course lists 12 skills ("I can …"); a skill counts as **Can do** when the checkpoint of every module that teaches it is passed.

**Placement test.** Learners who already know some OOP can take an optional 14-question test. It opens the modules they already know, but they still need to pass those modules' checkpoints. Module 6 has no placement questions.

**Prerequisites.** Python basics: variables, `if`, loops, functions, lists and dictionaries, and `try`/`except`. All Python runs inside the app; learners do not need to install Python.

Requires KGPractica 0.3.1 or newer. Learners' forks are named `<register number>_oop01`.
