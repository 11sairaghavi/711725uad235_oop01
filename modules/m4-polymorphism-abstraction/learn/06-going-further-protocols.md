## Going further: Protocols

An abstract class needs children to inherit from it. A `Protocol` (from `typing`) describes the methods an object needs **without** any inheritance: it is duck typing written down.

```python
from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str:
        ...


class Button:
    def draw(self):
        return "[ OK ]"


def render(item: Drawable) -> None:
    print(item.draw())


render(Button())
print(isinstance(Button(), Drawable))
```

Tools such as `mypy` read the type hint `item: Drawable` and warn before the program runs if you pass something without `draw`. `@runtime_checkable` also lets `isinstance` check for the methods.
