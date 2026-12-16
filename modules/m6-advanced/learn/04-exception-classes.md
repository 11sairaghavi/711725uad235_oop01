## Your own exceptions

Exceptions are classes, and inheriting from `Exception` makes your own. A small **hierarchy** lets callers catch one specific error or the whole family:

```python
class PaymentError(Exception):
    pass


class CardDeclined(PaymentError):
    def __init__(self, reason):
        self.reason = reason
        super().__init__(f"card declined: {reason}")


class Timeout(PaymentError):
    pass


for error in [CardDeclined("expired"), Timeout("no reply")]:
    try:
        raise error
    except CardDeclined as e:
        print("tell the customer:", e.reason)
    except PaymentError as e:
        print("try again later:", type(e).__name__)
```

:::interactive{type="dsa" id="exception-bubbles"}
:::

- Put the **most specific** `except` first; Python uses the first that matches.
- Pass the message to `super().__init__` so `str(e)` shows it.
- Extra attributes, like `reason`, let the handler act on details.
