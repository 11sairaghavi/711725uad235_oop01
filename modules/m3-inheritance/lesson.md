# Inheritance

Inheritance builds a new class from an existing one. The child class gets everything the parent has, and can add to it or change it.

## The is-a test

Use inheritance when the child **is a** kind of the parent: a manager is an employee, an e-book is a book. If the sentence only works as "has a" (a car has an engine), use composition instead (module 4).

```mermaid
flowchart BT
    Manager --> Employee
    Intern --> Employee
    Employee --> object
```

The diagram shows `Manager` and `Intern` inheriting from `Employee`, which inherits from `object`. Arrows point from child to parent.

## Child classes and overriding

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def intro(self):
        return f"I am {self.name}: {self.speak()}"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Fish(Animal):
    pass


print(Dog("Rex").intro())
print(Fish("Nemo").intro())
```

A method lookup starts at the object's own class and moves up through its parents:

:::interactive{type="dsa" id="method-lookup"}
:::

## super()

`super()` gives you the parent's version of a method. Use it to run the parent's `__init__`, and to **extend** a method rather than replace it.

```python trace
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


m = Manager("Meena", 80000, 5000)
total = m.pay()
```

:::interactive{type="dsa" id="super-init"}
:::

## isinstance and issubclass

`isinstance(obj, Parent)` is `True` for objects of the parent **and** of every child. `issubclass(Child, Parent)` checks classes. Every class inherits from `object` in the end.

## Multi-level inheritance and the MRO

Chains can be several levels deep, and a class can have more than one parent. Python searches classes in the **method resolution order**, `Class.__mro__`: the class, then its parents left to right, with a shared parent coming after all of its children.

:::interactive{type="dsa" id="diamond-mro"}
:::

```python
class A:
    def greet(self):
        return ["A"]


class B(A):
    def greet(self):
        return ["B"] + super().greet()


class C(A):
    def greet(self):
        return ["C"] + super().greet()


class D(B, C):
    def greet(self):
        return ["D"] + super().greet()


print([k.__name__ for k in D.__mro__])
print(D().greet())
```

`super()` moves to the **next class in the MRO**, so every class in the diamond runs once, and `A` runs last.

## Mixins

A mixin adds one ability to any class that lists it as a parent. Keep mixins small, without an `__init__`, and list them before the main parent.

:::callout{type="tip" title="Keep hierarchies shallow"}
Two or three levels are usually enough. Deep chains are hard to follow: to understand one class you must read all its ancestors. When in doubt, prefer composition (module 4).
:::

## Going further: inheriting from built-ins

`class UniqueList(list)` can change `append` and keep everything else. Built-in methods do not call one another, so override every method that must change.
