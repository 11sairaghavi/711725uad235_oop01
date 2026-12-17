class UniqueList(list):
    def append(self, item):
        if item not in self:
            super().append(item)

    def extend(self, iterable):
        for item in iterable:
            self.append(item)

tags = UniqueList()
tags.append("python")
tags.append("oop")
tags.append("python")
tags.extend(["oop", "classes"])
print(tags)
print(len(tags))

