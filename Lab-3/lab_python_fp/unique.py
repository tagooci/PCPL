class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.casefold()
            if key not in self.seen:
                self.seen.add(key)
                return item
        raise StopIteration


if __name__ == '__main__':
    data = ['a', 'A', 'B', 'b', 'a']
    print(list(Unique(data)))
    print(list(Unique(data, ignore_case=True)))
    print(list(Unique(i % 3 for i in range(10))))
