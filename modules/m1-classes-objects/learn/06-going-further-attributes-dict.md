## Going further: where attributes live

Every object keeps its attributes in a dictionary, `obj.__dict__`. `vars(obj)` gives the same dictionary. Python lets you add attributes to an object at any time, even outside the class:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Point(2, 3)
print(vars(p))
p.label = "start"
print(vars(p))
print(type(p).__name__)
```

This flexibility is handy, but attributes added outside `__init__` are easy to miss. Good practice: create every attribute in `__init__`.
