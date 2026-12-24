class HashTable:

    class Bucket_Node:
        def __init__(self, key, value):
            self.key = key
            self.value = value
            self.next = None

    class Hash_Bucket: #LinkedList
        
        def __init__(self):
            self.head = None
            self.tail = None
            self.size = 0

        def append(self, key, value):
            new_node = HashTable.Bucket_Node(key, value)
            if self.head == None:
                self.head = new_node
                self.tail = new_node
                self.size += 1
                return
            current = self.head
            while current is not None:
                if current.key == key:
                    print("Key already exists")
                    return
                current = current.next
            self.tail.next = new_node
            self.tail = new_node
            self.size += 1

        def update(self, key, value):
            current = self.head
            while current is not None:
                if current.key == key:
                    current.value = value
                    return
                current = current.next
            new_node = HashTable.Bucket_Node(key, value)
            if self.head == None:
                self.head = new_node
                self.tail = new_node
                self.size += 1
                return
            self.tail.next = new_node
            self.tail = new_node
            self.size += 1

        def remove(self, key):
            if self.head is None:
                return
            if self.head.key == key:
                old_head = self.head
                if self.head is self.tail:
                    self.tail = None
                self.head = self.head.next
                old_head.next = None
                self.size -= 1
                return
            current = self.head
            while current.next is not None:
                if current.next.key == key:
                    if current.next is self.tail:
                        current.next = None
                        self.tail = current
                        self.size -= 1
                        return
                    remove_node = current.next
                    current.next = current.next.next
                    remove_node.next = None
                    self.size -= 1
                    return
                current = current.next

        def pop(self, key):
            if self.head is None:
                return None
            if self.head.key == key:
                pop_node = self.head
                if self.head is self.tail:
                    self.tail = None
                self.head = self.head.next
                self.size -= 1
                return pop_node.value
            current = self.head
            while current.next is not None:
                if current.next.key == key:
                    if current.next is self.tail:
                        pop_node = self.tail
                        current.next = None
                        self.tail = current
                        self.size -= 1
                        return pop_node.value
                    pop_node = current.next
                    current.next = current.next.next
                    pop_node.next = None
                    self.size -= 1
                    return pop_node.value
                current = current.next

        def find_key(self, key): #returns a whole node
            current = self.head
            while current is not None:
                if current.key == key:
                    return current
                current = current.next

        def get_value(self, key):
            current = self.head
            while current is not None:
                if current.key == key:
                    return current.value
                current = current.next

        def __len__(self):
            return self.size

        def __str__(self):
            loader_list = []
            current = self.head
            while current is not None:
                loader_list.append(f"({current.key}:{current.value})")
            return '[' + '->'.join(loader_list) + ']'

        def __iter__(self):
            current = self.head
            while current is not None:
                yield current.key
                current = current.next

        def keys(self):
            key_list = []
            current = self.head
            while current is not None:
                key_list.append(current.key)
                current = current.next
            return key_list
        
        def values(self):
            value_list = []
            current = self.head
            while current is not None:
                value_list.append(current.value)
                current = current.next
            return value_list

        def items(self):
            items_list = []
            current = self.head
            while current is not None:
                items_list.append((current.key, current.value))
            return items_list

    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.buckets = [None]*self.capacity

    def hashu(self, value):
        hash_code = 0
        itero_index = 1
        width = 2 ** 32 #Width Limiter set to 32bits
        #int/float/bools
        if isinstance(value, (int, float)):
            sign = -1 if value < 0 else 1
            if isinstance(value, bool):
                return 1 if value else 0
            if isinstance(value, float):
                #get upto 5 rounded decimal places as a new int
                decimal_part = int(round(value - int(value),5) * 100000)
                hash_code -= decimal_part
                value = int(value) #convert it to int, because we have extracted the decimal data
            itero_index = 1  
            if value in range(-width, width+1):
                return hash_code + value
            else:
                while value not in range(-width, width+1):
                    hash_code = hash_code*4 + ((value%(sign*10)) + (itero_index%17)*((-1)**(itero_index%2))) * ((-7) ** (itero_index%5))
                    itero_index += 1
                    value //= 10
                return hash_code % (sign*(2**32))
        #complex
        elif isinstance(value, complex):
            return (self.hashu(value.real) - 3*self.hashu(value.imag)) % 2**32
        #strings
        if isinstance(value, str):
            for i in value:
                hash_code = hash_code*31 + (itero_index * (ord(i) % 13) * (-11**itero_index))
                itero_index += 1
            return hash_code % (2**32)
        #ITERABLES
        for i in value:
            hash_code = hash_code*31 + (-7)*(itero_index%32) + self.hashu(i)
            itero_index += 1
        return hash_code % 2**32

    def _get_index(self, key):
            return self.hashu(key) % self.capacity

    def insert(self, key, value):
        hash_index = self._get_index(key)
        if not self.buckets[hash_index]:
            self.buckets[hash_index] = self.Hash_Bucket()
        self.buckets[hash_index].append(key, value)
        self.size += 1
        if (self.size/self.capacity >= 0.75) and (self.capacity >= 4): #load factor = size/capacity
            self._resize()

    def lookup(self, key):
        hash_index = self._get_index
        for k,v in self.buckets[hash_index].items():
            if k == key:
                return v
        print("Key not found")

    def delete(self, key):
        hash_index = self._get_index
        for k in self.buckets[hash_index]:
            if k == key:
                self.buckets[hash_index].remove(key)

    def pop(self, key):
        hash_index = self._get_index
        for k in self.buckets[hash_index]:
            if k == key:
                return self.buckets[hash_index].pop(key)

    def _resize(self):
        self.capacity *= 2
        new_buckets_list = [None]*self.capacity
        for bucket in self.buckets:
            if bucket:
                for k,v in bucket.items():
                    new_index = self._get_index(k)
                    if not new_buckets_list[new_index]:
                        new_buckets_list[new_index] = self.Hash_Bucket()
                    new_buckets_list[new_index].append(k,v)

    def __contains__(self, key):
        hash_index = self._get_index
        for k in self.buckets[hash_index]:
            if k == key:
                return True
        return False

    def __iter__(self):
        for bucket in self.buckets:
            if bucket:
                for key in bucket:
                    yield key

    def __len__(self):
        return self.size

    def __str__(self):
        loader_list = []
        for bucket in self.buckets:
            if bucket:
                for k,v in bucket.items():
                    loader_list.append(f"{k}:{v}")
        return '{' + ' '.join(loader_list) + '}'

    def __repr__(self):
        temp = self.size-1
        width = 0
        while temp > 0:
            width += 1
            temp //= 10
        loader_list = ['‾'*width]
        index = 0
        for bucket in self.buckets:
            if bucket:
                loader_list.append('|' + f'{index}'.center(width) + '| => ' + str(bucket))
            loader_list.append('|' + f'{index}'.center(width) + '|')
            index += 1
        return '\n'.join(loader_list)