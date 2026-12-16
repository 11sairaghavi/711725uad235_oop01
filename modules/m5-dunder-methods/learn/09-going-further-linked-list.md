## Going further: a linked list

A **linked list** is a chain of `Node` objects; each holds a value and points to the next node. Press **Visualize** and watch the arrows between the objects:

```python trace
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new = Node(value)
        if self.head is None:
            self.head = new
            return
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = new


lst = LinkedList()
lst.append(1)
lst.append(2)
lst.append(3)
```

:::interactive{type="dsa" id="linked-list-append"}
:::

A generator makes `__iter__` short: `yield` hands out one value and pauses until the loop asks for the next.

```python
def walk(node):
    while node:
        yield node
        node = node.get("next")


chain = {"value": 1, "next": {"value": 2, "next": None}}
print([n["value"] for n in walk(chain)])
```
