class HashTable:

    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.buckets = [None]*self.capacity

    def hashu(self, value):
        hash_value = 0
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
                hash_value -= decimal_part
                value = int(value) #convert it to int, because we have extracted the decimal data
            itero_index = 1  
            if value in range(-width, width+1):
                return hash_value + value
            else:
                while value not in range(-width, width+1):
                    hash_value = hash_value*4 + ((value%(sign*10)) + (itero_index%16)*((-1)**(itero_index%2))) * ((-8) ** (itero_index%5))
                    itero_index += 1
                    value //= 10
                return hash_value % (sign*(2**32))
        #complex
        elif isinstance(value, complex):
            return (self.hashu(value.real) - 3*self.hashu(value.imag)) % 2**32
        #strings
        if isinstance(value, str):
            for i in value:
                hash_value = hash_value*22 + (itero_index * (ord(i) % 12) * (-8**itero_index))
                itero_index += 1
            return hash_value % (2**32)
        #ITERABLES
        for i in value:
            hash_value = hash_value*22 + (-8)*(itero_index%32) + self.hashu(i)
            itero_index += 1
        return hash_value % 2**32
  
"""|##################################+++++++++++++++++++++++---------------::::|[END]|::::---------------+++++++++++++++++++++++##################################|"""     

ht = HashTable()

print("\n--- NUMBERS ---")
print(ht.hashu(42))
print(ht.hashu(42.0))
print(ht.hashu(42.00))
print(ht.hashu(-42))
print(ht.hashu(-42.0))
print(ht.hashu(0))
print(ht.hashu(2**100))
print(ht.hashu(42.75))
print(ht.hashu(-19.625))
print(ht.hashu(0.0))

print("\n--- BIG NUMBERS ---")
print(ht.hashu(2**32))
print(ht.hashu(2**12))
print(ht.hashu(2**32 + 1))
print(ht.hashu(2**64))
print(ht.hashu(2**64 + 1))
print(ht.hashu(2**128))
print(ht.hashu(2**256))
print(ht.hashu(10**100))
print(ht.hashu(10**500))

print("\n--- BIG NEGATIVE NUMBERS ---")
print(ht.hashu(-(2**64)))
print(ht.hashu(-(2**128)))
print(ht.hashu(-(10**100)))

print("\n--- COMPLEX ---")
print(ht.hashu(3 + 4j))
print(ht.hashu(4 + 3j))
print(ht.hashu(-3 + 4j))
print(ht.hashu(0 + 0j))
print(ht.hashu(42 + 0j))
print(ht.hashu(0 + 42j))

print("\n--- STRINGS ---")
print(ht.hashu("Megatron"))
print(ht.hashu("Optimus"))
print(ht.hashu("Starscream"))
print(ht.hashu("Soundwave"))
print(ht.hashu(""))
print(ht.hashu("AAAAAA"))
print(ht.hashu("AAAAAAA"))
print(ht.hashu("oooooo"))
print(ht.hashu("123456789"))

print("\n--- ITERABLES ---")
print(ht.hashu(["A", "B", "C"]))
print(ht.hashu(("A", "B", "C")))
print(ht.hashu(["M", "E", "G", "A"]))
print(ht.hashu(("F", "2", "2")))

print("\n--- NESTED ITERABLES ---")
print(ht.hashu([["A", "B"], ["C", "D"]]))
print(ht.hashu(("AB", "CD")))
print(ht.hashu(["MEGATRON", "OPTIMUS"]))

print("\n--- BOOLEAN ---")
print(ht.hashu(True))
print(ht.hashu(False))