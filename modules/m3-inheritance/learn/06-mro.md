## The method resolution order (MRO)

When you call a method, Python searches a fixed list of classes, the **MRO**, and uses the first match. Every class has it in `__mro__`.

A class can have **more than one parent**: `class D(B, C)`. If `B` and `C` share the parent `A`, the classes form a diamond. Python still builds one straight line: the class itself, then its parents from left to right, and a shared parent only after all its children.

:::interactive{type="dsa" id="diamond-mro"}
:::

```python
class A:
    pass


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


print([k.__name__ for k in D.__mro__])
```

:::callout{type="important" title="super() means next in the MRO"}
`super()` does not simply mean "my parent". It means **the next class in the object's MRO**. In the diamond, `super()` inside `B` leads to `C` when the object is a `D`. That is how every class in the diamond runs exactly once.
:::
