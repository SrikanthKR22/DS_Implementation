class Stack:

    def __init__(self, size:int):
        self.stack = []
        if size < 0:
            raise ValueError("Stack Size Cannot Be Negative")
        self.size = size


    def push(self, value):
        if len(self.stack) < self.size:
            self.stack.append(value)
        else:
            raise OverflowError("Stack OverFlow")

    def pop(self):
        if not self.stack:
            raise IndexError("Stack UnderFlow")
        return self.stack.pop()

    def peek(self):
        if not self.stack:
            raise IndexError("Stack UnderFlow")
        return self.stack[-1]

    def search(self, value):
        index = 0
        for i in self.stack:
            if i == value:
                return index 
            index += 1
        raise ValueError("Value Not Found")

    def count(self, value):
        counter = 0
        for i in self.stack:
            if i == value:
                counter += 1
        return counter
    
    def is_empty(self):
        return len(self.stack) == 0

    def clear(self):
        self.stack.clear()
        
    def __len__(self):
        return len(self.stack)

    def __str__(self):
        return str(self.stack)

    def __iter__(self):
        for i in self.stack:
            yield i