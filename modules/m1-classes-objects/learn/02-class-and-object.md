## A class and its objects

A **class** is a blueprint. An **object** (also called an *instance*) is one thing built from it. One `Student` class can build as many students as you like, and each one keeps its own data.

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


asha = Student("Asha", 91)
ravi = Student("Ravi", 78)
asha.marks = 95
print(asha.name, asha.marks)
print(ravi.name, ravi.marks)
```

Press **Play** to watch the two objects being built:

:::interactive{type="dsa" id="blueprint-objects"}
:::

Class names use `CapitalWords`. Calling the class, `Student(...)`, builds a new object.
