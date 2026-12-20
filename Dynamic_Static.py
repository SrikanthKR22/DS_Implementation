class Stack:

    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if not self.stack:
            raise IndexError
        return self.stack.pop()

    def peek(self):
        if not self.stack:
            raise IndexError
        return self.stack[-1]

    def search(self, value):
        index = 0
        for i in self.stack:
            if i == value:
                return index 
            index += 1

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