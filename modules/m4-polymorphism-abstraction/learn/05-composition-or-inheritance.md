## Composition or inheritance?

| Ask | Choose |
|---|---|
| Is the new class truly **a kind of** the other, everywhere it is used? | inheritance |
| Does it only **use** or **contain** the other? | composition |
| Do you want only **some** of the other's methods? | composition |
| Might the part change while the program runs (a new engine, a new strategy)? | composition |

```python
class Stack:
    def __init__(self):
        self._items = []          # has a list, so only these three methods exist

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def peek(self):
        return self._items[-1]


s = Stack()
s.push(1)
s.push(2)
print(s.pop(), s.peek())
```

`class Stack(list)` would also give `insert`, `sort` and indexing, which break the stack's rules. A common guideline: **favour composition over inheritance**.
