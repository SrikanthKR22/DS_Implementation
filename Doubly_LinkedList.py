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
        pass

    def pop(self, pop_index):
        pass

    def remove(self, value):
        pass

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

#|------------------------------------------------------------------------|END|------------------------------------------------------------------------|#

dll = Doubly_LinkedList()
print()
print(dll)
dll.prepend(5)
dll.append(10)
dll.append(20)
dll.append(20)
dll.append(30)
dll.prepend(0)
print(dll)
print(len(dll))
#print(dll.count(5), dll.count(20), dll.count(2))
print(dll.get(0), dll.get(-1), dll.get(5), dll.get(7), "lol")
#print(dll.find(20), dll.find(1), dll.find(5), dll.find(30))
dll.clear()
print(dll)
print()