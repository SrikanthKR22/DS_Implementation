class Doubly_LinkedList:

    class Node:
        def __init__(self, data):
            self.data = data
            self.prev = None
            self.next = None
        def __str__(self):
            return f"{self.data}"

    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        new_node = self.Node(data)
        if self.head is None:          
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node

    def prepend(self, data):
        new_node = self.Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def insert(self, insert_index, value):
        new_node = self.Node(value)
        if insert_index < 0:
            insert_index += len(self)+1
            if insert_index < 0:
                print("Index Out Of Bounds")
                return
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        if insert_index == 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
            return
        iter_index = 0
        current = self.head
        while current is not None:
            if iter_index == insert_index-1:
                if current is self.tail:
                    self.tail.next = new_node
                    new_node.prev = self.tail
                    self.tail = new_node
                    return
                current.next.prev = new_node
                new_node.next = current.next
                current.next = new_node
                new_node.prev = current
                return
            current = current.next
            iter_index += 1
        print("Index Out Of Bounds")

    def pop(self, pop_index=-1):
        if self.head is None:
            return
        if pop_index < 0:
            pop_index += len(self)
            if pop_index < 0:
                print("Index Out Of Bounds")
                return
        if self.head is self.tail:
            pop_node = self.head
            self.head = None
            self.tail = None
            return pop_node
        iter_index = 0
        current = self.head
        if pop_index == 0:
            pop_node = self.head
            self.head = self.head.next
            self.head.prev = None
            pop_node.next = None
            return pop_node
        while current is not None:
            if iter_index == pop_index:
                if current is self.tail:
                    pop_node = self.tail
                    current.prev.next = None
                    self.tail = current.prev
                    pop_node.prev = None
                    return pop_node
                current.next.prev = current.prev
                current.prev.next = current.next
                current.prev = None
                current.next = None
                return current
            current = current.next
            iter_index += 1

    def remove(self, value):
        if self.head is None:
            return
        if self.head is self.tail and self.head.data == value:
            self.head = None
            self.tail = None
            return
        if self.head.data == value:
            self.head = self.head.next
            self.head.prev.next = None
            self.head.prev = None
            return
        current = self.head
        while current is not None:
            if current.data == value:
                if current is self.tail:
                    self.tail = current.prev
                    self.tail.next = None
                    current.prev = None
                    return
                current.prev.next = current.next
                current.next.prev = current.prev
                current.prev = None
                current.next = None
                return
            current = current.next

    def get(self, index):
        if index < 0:
            index += len(self)
            if index < 0:
                print("Index Out of Bounds")
                return
        iter_index = 0
        current = self.head
        while current is not None:
            if iter_index == index:
                return current.data
            current = current.next
            iter_index += 1
        print("Index Out Of Bounds")

    def find(self, value):
        iter_index = 0
        current = self.head
        while current is not None:
            if current.data == value:
                return iter_index
            current = current.next
            iter_index += 1

    def count(self, value):
        counter = 0
        current = self.head
        while current is not None:
            if current.data == value:
                counter += 1
            current = current.next
        return counter

    def clear(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        return self.head is None

    def __iter__(self):
        if self.head is None:
            return
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def __len__(self):
        if self.head is None:
            return 0
        lenu = 0
        current = self.head
        while current is not None:
            lenu += 1
            current = current.next
        return lenu

    def __str__(self):
        if self.head is None:
            return '[<None>]'
        current = self.head
        loader_list = []
        while current is not None:
            if current is self.head:
                loader_list.append(f'{str(current)}(H)')
            else:
                loader_list.append(str(current))
            current = current.next
        return '[' + ']<->['.join(loader_list) + '(T)]->[<None>]'