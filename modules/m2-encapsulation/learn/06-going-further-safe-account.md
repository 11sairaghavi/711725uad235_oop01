## Going further: an object that guards itself

Put the ideas together: the real data hides in `_balance`, a read-only property shows it, and the only way to change it is through methods that check every request.

```python
class Wallet:
    def __init__(self):
        self._money = 0
        self._history = []

    @property
    def money(self):
        return self._money

    def add(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._money += amount
        self._history.append(("add", amount))


w = Wallet()
w.add(100)
print(w.money)
try:
    w.money = 1000000
except AttributeError:
    print("money is read-only")
```
