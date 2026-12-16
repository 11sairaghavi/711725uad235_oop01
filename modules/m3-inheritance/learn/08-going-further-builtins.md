## Going further: inheriting from built-in types

`list`, `dict` and `str` are classes, so you can inherit from them and change one behaviour while keeping all the others.

```python
class LoudList(list):
    def append(self, value):
        print("adding", value)
        super().append(value)


items = LoudList()
items.append(3)
items.append(1)
items.sort()
print(items, len(items))
```

A caution: built-in methods do not always call each other. `list.extend` does **not** call your `append`, so override every method whose behaviour must change. For larger changes, `collections.UserList` and `UserDict` are written in Python and are easier to extend.
