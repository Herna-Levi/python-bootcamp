# Counter class
# Attribute: count
# add,sub



class Counter:
    def __init__(self, count):
        self.count = count

    # plus one to count
    def add(self):
        self.count += 1

    def sub(self):
        self.count -= 2

counter = Counter(9)
counter.add()
counter.sub()
print(counter.count)
