## Class attributes

An attribute written in the class body, outside any method, belongs to the **class** and is shared by every object. Attributes set through `self` belong to **one object**.

```python
class Student:
    school = "KG College"     # one copy, shared by everyone

    def __init__(self, name):
        self.name = name      # one per object


a = Student("Asha")
b = Student("Ravi")
print(a.school, b.school)
a.school = "Other"            # creates a NEW attribute on a only
print(a.school, b.school, Student.school)
```

When you read `a.school`, Python looks on the object first, then on the class:

:::interactive{type="dsa" id="class-vs-instance"}
:::

To change a class attribute for everyone, assign through the class: `Student.school = "..."`.
