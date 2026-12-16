## Going further: __init_subclass__

`__init_subclass__` runs on the parent each time a new child class is **defined**. It is a simple way to make children register themselves, so new plugins need no changes anywhere else:

```python
class Command:
    registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Command.registry[cls.__name__.lower()] = cls


class Hello(Command):
    def run(self):
        return "hello!"


class Bye(Command):
    def run(self):
        return "goodbye!"


print(sorted(Command.registry))
print(Command.registry["hello"]().run())
```

This is the open/closed principle in action: adding a command means adding a class, nothing more.
