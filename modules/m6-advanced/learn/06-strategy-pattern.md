## Design patterns: Strategy

A **design pattern** is a proven, named solution to a common design problem. **Strategy** puts each interchangeable way of doing a job in its own class with the same method, and lets the main object hold whichever one it needs:

:::interactive{type="dsa" id="strategy-swap"}
:::

```python
class ByName:
    def key(self, student):
        return student[0]


class ByMarks:
    def key(self, student):
        return -student[1]


class Report:
    def __init__(self, order):
        self.order = order

    def rows(self, students):
        return sorted(students, key=self.order.key)


data = [("Ravi", 78), ("Asha", 91), ("Meena", 85)]
report = Report(ByName())
print(report.rows(data))
report.order = ByMarks()
print(report.rows(data))
```

`Report` never checks which strategy it holds: it is polymorphism plus composition. Other patterns you will meet: **Factory** (a class method that builds the right object), **Observer** (objects notified when something changes) and **Adapter** (a wrapper that gives an object the method names another class expects).
