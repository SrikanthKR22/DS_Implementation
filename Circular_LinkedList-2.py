class CircLinkedList:

    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None

        def __str__(self):
            return f'{self.data}'

    def __init__(self):
        self.head = None
        self.tail = None

    def prepend(self, data):
        new_node = self.Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
            return
        new_node.next = self.head
        self.head = new_node
        self.tail.next = self.head

    def append(self, data):
        new_node = self.Node(data)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node #this automatically makes head and tail to point to one another
            return
        self.tail.next = new_node
        self.tail = new_node
        new_node.next = self.head

    def insert(self, index, value):
        pass

    def head_pop(self):
        if self.head is None:
            return None
        if self.head is self.tail:
            rtn_node = self.head
            rtn_node.next = None
            self.head = None
            self.tail = None
            return rtn_node
        rtn_node = self.head
        new_head = self.head.next
        self.head.next = None
        self.head = new_head
        self.tail.next = self.head
        return rtn_node

    def pop(self, pop_index):
        pass

    def remove(self, value):
        pass

    def clear(self):
        self.head = None
        self.tail = None

    def count(self, value):
        if self.head is None:
            return 0
        count = 0
        if self.head.data == value:
            count += 1
        current = self.head.next
        while current is not self.head:
            if current.data == value:
                count += 1                
            current = current.next
        return count

    def get(self, search_index):
        if self.head is None:
            return
        if search_index == 0:
            return self.head.data
        if search_index < 0:
            search_index = search_index + len(self) + 1
            if search_index < 0:
                print("Index Out Of Bounds!")
                return
        iter_index = 1
        current = self.head.next
        while current is not self.head:
            if iter_index == search_index:
                return current.data
            current = current.next
            iter_index += 1
        print("Index Out Of Bounds")

    def find(self, value):
        if self.head is None:
            return -1
        if self.head.data == value:
            return 0
        index = 1
        current = self.head.next
        while current is not self.head:
            if current.data == value:
                return index
            index += 1
            current = current.next
        return -1

    def is_empty(self):
        return self.head is None

    def __iter__(self):
        if self.head is None:
            return
        yield self.head.data
        current = self.head.next
        while current is not self.head:
            yield current.data
            current = current.next

    def __len__(self):
        if self.head is None:
            return 0
        lenu = 1
        current = self.head
        while current.next is not self.head:
            lenu += 1
            current = current.next
        return lenu

    def __str__(self):
        loader_list = []
        if self.head is None:
            return "None"
        if self.head == self.tail:
            return '[' +  str(self.head) + '(H)(T)' + ']'
        loader_list.append(str(self.head)+'(H)')
        current = self.head.next
        while current is not self.head:
            loader_list.append(str(current))
            current = current.next
        loader_list[-1] += '(T)'
        return '[' + ']->['.join(loader_list) + '] -> [(H)]'

#|------------------------------------------------------------------------|END|------------------------------------------------------------------------|#

print()
cll = CircLinkedList()
print(cll)
cll.prepend(5)
print(cll)
cll.append(10)
cll.append(20)
cll.append(30)
print(cll)
cll.prepend(1)
print(cll)
'''cll.append(10)
cll.append(20)
print()
cll.head_pop()
print(cll)
cll.pop()
print(cll)'''