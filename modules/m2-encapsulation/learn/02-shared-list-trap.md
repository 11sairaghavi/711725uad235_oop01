## The shared list trap

A list (or dict) written in the class body is created **once** and shared by every object. Appending through one object changes it for all:

:::interactive{type="dsa" id="shared-list-trap"}
:::

```python trace
class Team:
    members = []

    def __init__(self, name):
        self.name = name


red = Team("red")
blue = Team("blue")
red.members.append("Asha")
blue.members.append("Ravi")
print(red.members)
```

The fix: create the list in `__init__`, so each object gets its own.

```python
class Team:
    def __init__(self, name):
        self.name = name
        self.members = []


red = Team("red")
blue = Team("blue")
red.members.append("Asha")
print(red.members, blue.members)
```
