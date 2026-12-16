## Design principles

Four principles that keep classes easy to change:

| Principle | In one line | Smell when broken |
|---|---|---|
| **Single responsibility** | one class, one job | a `Student` class that also sends emails and draws charts |
| **Open/closed** | add new classes instead of editing working ones | a growing `if kind == ...` chain |
| **Liskov substitution** | a child works anywhere its parent does | a child that raises errors for methods the parent supports |
| **Composition over inheritance** | build from parts unless it truly is-a | deep chains of classes inheriting just to reuse code |

```python
class Report:
    def __init__(self, rows):
        self.rows = rows

    def total(self):
        return sum(self.rows)


class ConsolePrinter:            # printing is a separate job
    def show(self, report):
        print("Total:", report.total())


ConsolePrinter().show(Report([10, 20, 30]))
```

Together with encapsulation, inheritance, polymorphism and abstraction, these principles are what interviewers mean by "good OOP design".
