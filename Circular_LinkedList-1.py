class LinkedList:

    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None

    def __init__(self):
        self.head = None
        self.tail = None
            
    def append(self, data):
        new_node = self.Node(data)
        
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            self.tail.next = self.head
            return
        self.tail.next = new_node
        self.tail = new_node
        self.tail.next = self.head

    def prepend(self, data):
        new_head_node = self.Node(data)
        new_head_node.next = self.head
        self.head = new_head_node
        if self.tail is None:
            self.tail = new_head_node
        self.tail.next = self.head

    def insert(self, insert_index, data):
        insert_item = self.Node(data)
        current = self.head
        if self.head is None:
            self.head = insert_item
        if self.tail is None:
            self.tail = insert_item
        print(self.head.data, self.tail.data)
        
        if insert_index == 0:
            insert_item.next = self.head
            self.head = insert_item
            self.tail.next = self.head
            return

        if insert_index < 0:
            insert_index = insert_index + len(self) + 1
            if insert_index < 0:
                print("Index Out Of Bounds!")
                return
        
        iter_index = 0
        while (current is not None) and (iter_index < insert_index):
            if iter_index == insert_index-1:
                insert_item.next = current.next
                current.next = insert_item
                if insert_item.next is None:
                    self.tail = insert_item
                    self.tail.next = self.head
                return
            iter_index += 1
            current = current.next
        print("Index Out Of Bounds!")

    def delete(self, del_index):
        current = self.head

        if del_index == 0:
            self.head = current.next if current is not None else None
            self.tail.next = self.head
            current.next = None #doubt
            if self.head is None:
                self.tail = None
            return

        elif del_index < 0:
            del_index = del_index + len(self)
            if del_index < 0:
                print("Index Out Of Bounds!")
                return

        iter_index = 0
        while (current is not None) and (iter_index < del_index):
            if iter_index == del_index-1:
                if current.next is None: #change
                    print("Index Out OF Bounds!")
                    return
                current.next = current.next.next
                if current.next is None:
                    self.tail = current
                if self.head is None:
                    self.tail = None
                return
            iter_index += 1
            current = current.next

        print("Index Out Of Bounds!")

    def search(self, target):
        current = self.head
        while current is not None:
            if current.data == target:
                return True
            current = current.next
        return False

    def __str__(self):
        current = self.head
        str_list = []
        while (current is not None):
            str_list.append(f"|{current.data}|")
            current = current.next
            if current.next.data is self.head.data:
                break

        end = '|None|' if self.head is None else '|H|'
        str_list.append(end)
        return "->".join(str_list)

    def __len__(self):
        lenu = 0
        current = self.head
        while current is not None:
            lenu += 1
            current = current.next
            if current.data is self.tail.data:
                lenu += 1
                break
        return lenu

print()

ll = LinkedList()
"""ll.append(10)
ll.append(20)
ll.append(30)
ll.prepend(0)
ll.insert(2,15)
print(ll)"""
ll.insert(0, 0)
print(ll)
ll.insert(2,5)
ll.insert(1,5)
print(ll)
ll.insert(0,'o')
print(ll)
#print("Length: ", len(ll))
#ll.insert()
#print(ll)
#ll.insert(-1, 40)

print()