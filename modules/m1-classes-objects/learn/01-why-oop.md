## Why classes?

Imagine keeping students in three separate lists:

```python
names = ["Asha", "Ravi"]
marks = [91, 78]
emails = ["asha@college.in", "ravi@college.in"]

# Ravi leaves: remove him from every list, at the same position
names.pop(1)
marks.pop(1)
print(names, marks, emails)
```

We forgot `emails`, and now the lists are out of step. Nothing warns us.

A **class** keeps one student's data together in one **object**, along with the code that works on it:

- **attributes**: the data an object holds (`name`, `marks`);
- **methods**: the things it can do (`describe()`, `add_marks()`).

You already use objects every day: `"hi".upper()` calls the `upper` method of a string object, and `[3, 1].sort()` calls the `sort` method of a list object. Now you will write your own.
