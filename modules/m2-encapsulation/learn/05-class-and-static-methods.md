## Class methods and static methods

| Kind | Decorator | First parameter | Typical use |
|---|---|---|---|
| instance method | none | `self`, the object | most methods |
| class method | `@classmethod` | `cls`, the class | another way to build objects |
| static method | `@staticmethod` | none | a helper that belongs with the class |

```python
class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    @classmethod
    def from_string(cls, text):
        day, month, year = (int(part) for part in text.split("-"))
        return cls(day, month, year)

    @staticmethod
    def is_weekend_day(name):
        return name in ("Saturday", "Sunday")


d = Date.from_string("15-08-1947")
print(d.year)
print(Date.is_weekend_day("Sunday"))
```

`return cls(...)` rather than `return Date(...)` means a child class calling `from_string` gets an object of the child class.
