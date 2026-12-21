class CircularQueue:

    def __init__(self, capacity):
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")
        self.capacity = capacity
        self.queue = [None] * self.capacity
        self.front = -1
        self.rear = -1
        self.size = 0
    
    def enqueue(self, value):
        if self.size == self.capacity:
            raise OverflowError("Queue is full")
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear+1) % self.capacity
        self.queue[self.rear] = value

        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise IndexError("Queue is empty")
        dequeue_node = self.queue[self.front]
        self.queue[self.front] = None
        if self.size == 1:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front+1) % self.capacity
        self.size -= 1
        return dequeue_node

    def peek(self):
        if self.size == 0:
            raise IndexError("Queue is empty")
        return self.queue[self.front]

    def rear_value(self):
        if self.size == 0:
            raise IndexError("Queue is empty")
        return self.queue[self.rear]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def clear(self):
        self.queue = [None]*self.capacity
        self.front = -1
        self.rear = -1
        self.size = 0

    def __len__(self):
        return self.size

    def __str__(self):  
        if self.size == 0:
            return '[<None>]'
        if self.size == 1:
            return f'[(F)(R){self.queue[self.front]}]'  
        loader_list = [f'[(F){self.queue[self.front]}']
        i = (self.front+1) % self.capacity
        while i != self.rear:
            loader_list.append(f'{self.queue[i]}')
            i = (i+1) % self.capacity
        loader_list.append(f'(R){self.queue[self.rear]}]')
        return ']->['.join(loader_list)

    def __iter__(self):
        i = self.front
        for _ in range(self.size):
            yield self.queue[i]
            i = (i + 1) % self.capacity


print()
cq = CircularQueue(5)
print(cq)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.enqueue(50)
print(cq)
cq.dequeue()
print(cq)
cq.dequeue()
print(cq)
cq.dequeue()
print(cq)
cq.dequeue()
print(cq)
cq.dequeue()
print(cq)
cq.dequeue()
print(cq)
print()