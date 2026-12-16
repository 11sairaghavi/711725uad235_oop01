## The container protocol

Make a class behave like a collection by passing each operation on to a list it holds:

| Method | Makes this work |
|---|---|
| `__len__` | `len(box)` |
| `__getitem__` | `box[0]`, `box[1:3]` |
| `__contains__` | `"x" in box` |
| `__iter__` | `for item in box` |

```python
class Shelf:
    def __init__(self):
        self._books = []

    def add(self, book):
        self._books.append(book)

    def __len__(self):
        return len(self._books)

    def __getitem__(self, index):
        return self._books[index]

    def __contains__(self, book):
        return book in self._books

    def __iter__(self):
        return iter(self._books)


shelf = Shelf()
shelf.add("Emma")
shelf.add("Dune")
print(len(shelf), shelf[0], "Dune" in shelf)
for book in shelf:
    print(book)
```

Because `__getitem__` passes the index straight to the list, slices like `shelf[1:]` work too.
