## Duck typing

*"If it walks like a duck and quacks like a duck, it is a duck."*

Python does not check an object's class when you call a method; it only checks that the method exists. Two classes with no shared parent can still be used in the same place.

```python
class Duck:
    def sound(self):
        return "quack"


class Robot:
    def sound(self):
        return "beep"


def shout(thing):
    return thing.sound().upper()


print(shout(Duck()), shout(Robot()))
```

Python's own functions work this way: `len()` accepts anything with `__len__`, and `for` accepts anything you can iterate over.
