## A child class

Write the parent's name in brackets. The child inherits everything; any method it defines with the same name **overrides** the parent's version for its objects.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def intro(self):
        return f"I am {self.name}: {self.speak()}"


class Dog(Animal):
    def speak(self):
        return "Woof"


rex = Dog("Rex")
print(rex.intro())
```

`intro` lives in `Animal`, yet it prints "Woof". When it calls `self.speak()`, the search starts again from the object's own class, `Dog`:

:::interactive{type="dsa" id="method-lookup"}
:::
