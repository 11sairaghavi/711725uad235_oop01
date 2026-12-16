## Underscores: private by agreement

Python has no truly private attributes. Instead it uses naming conventions:

| Name | Meaning |
|---|---|
| `balance` | public: use it freely |
| `_balance` | internal: "please don't touch from outside". Python does not stop you. |
| `__pin` | Python renames it to `_Account__pin` inside the class, so a child class cannot clash with it by accident |

```python
class Account:
    def __init__(self):
        self._balance = 100
        self.__pin = "1234"

    def check(self, pin):
        return pin == self.__pin


acc = Account()
print(acc._balance)
print(hasattr(acc, "__pin"), acc._Account__pin)
print(acc.check("1234"))
```

Hiding data behind methods is called **encapsulation**: the object controls how its data changes.
