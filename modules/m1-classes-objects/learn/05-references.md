## Names point to objects

A variable does not hold an object; it **points** to one. `b = a` does not copy anything: now two names point to the same object.

:::interactive{type="dsa" id="aliasing"}
:::

```python trace
class Wallet:
    def __init__(self, money):
        self.money = money


a = Wallet(100)
b = a
b.money = 50
c = Wallet(50)
print(a.money, a is b, b is c)
```

- `a is b` asks: **the same object?**
- `a == b` asks: **equal?** For your own classes, `==` means the same as `is` until you teach it otherwise (module 5).
