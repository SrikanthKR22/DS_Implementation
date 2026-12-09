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

    def insert(self, insert_index=-1, value=None):
        new_node = self.Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.head.next = self.tail
            return
        if insert_index == 0:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = self.head
            return
        if insert_index < 0:
            insert_index += len(self) + 1
            if insert_index < 0:
                print("Index Out Of Bounds")
                return
        iter_index = 0
        current = self.head
        while iter_index < insert_index-1:
            current = current.next
            if current is self.head:
                print("Index Out Of Bounds")
                return
            iter_index += 1
        new_node.next = current.next
        current.next = new_node
        if new_node.next is self.head:
            self.tail = new_node

    def head_pop(self):
        if self.head is None:
            return None
        if self.head is self.tail:
            rtrn_node = self.head
            rtrn_node.next = None
            self.head = None
            self.tail = None
            return rtrn_node
        rtrn_node = self.head
        new_head = self.head.next
        self.head.next = None
        self.head = new_head
        self.tail.next = self.head
        return rtrn_node

    def pop(self, pop_index=None):
        if self.head is None:
            return
        if self.head is self.tail:
            rtrn_node = self.head
            self.head = None
            self.tail= None
            rtrn_node.next = None
            return rtrn_node
        if pop_index is None:
            rtrn_node = self.tail
            current = self.head
            while current.next is not self.tail:
                current = current.next
            self.tail = current
            self.tail.next = self.head
            rtrn_node.next = None
            return rtrn_node
        if pop_index == 0:
            rtrn_node = self.head
            new_head = self.head.next
            self.head = new_head
            self.tail.next = self.head
            rtrn_node.next = None
            return rtrn_node
        if pop_index < 0:
            pop_index += len(self)
            if pop_index < 0:
                print("Index Out Of Bounds!")
                return   
        current = self.head
        iter_index = 1
        while current.next is not self.head:
            if iter_index == pop_index:
                rtrn_node = current.next
                if current.next is self.tail:
                    current.next = self.head
                    self.tail = current
                    rtrn_node.next = None
                    return rtrn_node
                current.next = current.next.next
                rtrn_node.next = None
                return rtrn_node
            current = current.next
            iter_index += 1
        print("Index Out Of Bounds")

    def remove(self, value=None):    
        if self.head is None:
            print("Element not found")
            return
        if self.head is self.tail and self.head.data == value:
            self.head = None
            self.tail = None
            return
        if self.head.data == value:
            new_head = self.head.next
            self.head.next = None
            self.head = new_head
            self.tail.next = self.head
            return
        if self.tail.data == value:
            current = self.head
            while current.next is not self.tail:
                current = current.next
            remove_node = self.tail
            current.next = self.head
            self.tail = current
            remove_node.next = None
            return
        if self.head.next.data == value:
            remove_node = self.head.next
            self.head.next = self.head.next.next
            remove_node.next = None
            return
        current = self.head.next
        while current is not self.head:
            if current.next.data == value:
                remove_node = current.next
                current.next = current.next.next
                remove_node.next = None
                return
            current = current.next
        print("Element not found")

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
            search_index += len(self)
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
        return '[' + ']->['.join(loader_list) + ']->[(H)]'

#|------------------------------------------------------------------------|END|------------------------------------------------------------------------|#

print()
cll = CircLinkedList()
print(cll)
cll.prepend(5)
cll.append(10)
cll.append(20)
cll.append(30)
cll.prepend(1)
cll.append(40)
print(cll)
print()