# Attributes, encapsulation and properties

An object should look after its own data. This module covers where attributes live, how Python signals "internal" data, properties that check every change, and the two other kinds of method: class methods and static methods.

## Class attributes and instance attributes

Attributes in the class body belong to the class and are shared; attributes set on `self` belong to one object. Reading `obj.name` looks on the object first, then on the class. Assigning `obj.name = ...` always writes to the object.

```python
class Student:
    school = "KG College"
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count += 1


a = Student("Asha")
b = Student("Ravi")
print(Student.count, a.school)
a.school = "Other"
print(a.school, b.school)
```

:::interactive{type="dsa" id="class-vs-instance"}
:::

## The shared list trap

A mutable value (a list or dict) in the class body is shared by every object. Create it in `__init__` instead.

:::interactive{type="dsa" id="shared-list-trap"}
:::

```python trace
class Team:
    members = []

    def __init__(self, name):
        self.name = name


red = Team("red")
blue = Team("blue")
red.members.append("Asha")
blue.members.append("Ravi")
print(red.members is blue.members)
```

## Underscores

- `_name`: internal by agreement. Python does not enforce it.
- `__name`: renamed by Python to `_ClassName__name` (name mangling), which avoids clashes in child classes. It is not a lock.

Encapsulation means the object, not the code outside it, decides how its data changes.

## Properties

`@property` turns a method into something read like an attribute; `@name.setter` runs on every assignment.

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value <= 0:
            raise ValueError("radius must be positive")
        self._radius = value

    @property
    def diameter(self):
        return self._radius * 2


c = Circle(3)
print(c.diameter)
c.radius = 5
print(c.diameter)
try:
    c.diameter = 4
except AttributeError:
    print("diameter is read-only")
```

:::interactive{type="dsa" id="property-setter"}
:::

:::callout{type="tip" title="Start public"}
In Python, start with a plain attribute. You can turn it into a property later without changing any code that uses it: `obj.radius` still works.
:::

## Class methods and static methods

```python
class Pizza:
    def __init__(self, toppings):
        self.toppings = toppings

    @classmethod
    def margherita(cls):
        return cls(["cheese", "tomato"])

    @staticmethod
    def slices_for(people):
        return people * 2


p = Pizza.margherita()
print(p.toppings, Pizza.slices_for(3))
```

| Kind | Receives | Use it when |
|---|---|---|
| instance method | `self` | it needs this object's data |
| class method | `cls` | it builds objects or works with class data |
| static method | nothing | it is a helper that belongs with the class |

## Going further: an object that guards itself

Combine a hidden attribute, a read-only property and checking methods, and the only way to change the data is the right way. The Going further level asks you to build one, with a history of every change.
