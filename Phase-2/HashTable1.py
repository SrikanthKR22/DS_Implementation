class HashTable:

    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.buckets = [None]*self.capacity


    def hashu(self, value):
        hash_value = 0
        itero_index = 1
        #int/float/bools
        if isinstance(value, (int, float)):
            if isinstance(value, float):
                decimal_part = value - int(value)
                while int(decimal_part) != decimal_part:
                    decimal_part *= 10
                    decimal_part -= int(decimal_part)
                    print(decimal_part)
                #value = int(value) + self.hashu(decimal_part)
            if isinstance(value, bool):
                return 1 if value else 0
            sign = -1 if value < 0 else 1
            width = 2 ** 32 #Width Limiter set to 32bits
            while value not in range(-width, width+1):
                hash_value += value%10
                itero_index += 1
                value //= 10
            return hash_value
        #complex
        elif isinstance(value, complex):
            return self.hashu(value.real) - self.hashu(value.imag)
        #strings
        if isinstance(value, str):
            for i in value:
                hash_value += itero_index * (ord(i) % 5) * (-3**itero_index)
                itero_index += 1
            return hash_value
        #ITERABLES
        for i in value:
            hash_value += (-1)*(itero_index%5) + self.hashu(i)
            itero_index += 1
        return hash_value
  
"""|##################################+++++++++++++++++++++++---------------::::|[END]|::::---------------+++++++++++++++++++++++##################################|"""     

Mirdhu = HashTable()
print(Mirdhu.hashu(10.963))
'''
print("\n--- NUMBERS ---")
print(Mirdhu.hashu(42))
print(Mirdhu.hashu(42.0))
print(Mirdhu.hashu(42.00))
print(Mirdhu.hashu(-42))
print(Mirdhu.hashu(-42.0))
print(Mirdhu.hashu(0))
print(Mirdhu.hashu(2**100))
print(Mirdhu.hashu(42.75))
print(Mirdhu.hashu(-19.625))
print(Mirdhu.hashu(0.0))

print("\n--- BIG NUMBERS ---")
print(Mirdhu.hashu(2**32))
print(Mirdhu.hashu(2**12))
print(Mirdhu.hashu(2**32 + 1))
print(Mirdhu.hashu(2**64))
print(Mirdhu.hashu(2**64 + 1))
print(Mirdhu.hashu(2**128))
print(Mirdhu.hashu(2**256))
print(Mirdhu.hashu(10**100))
print(Mirdhu.hashu(10**500))

print("\n--- BIG NEGATIVE NUMBERS ---")
print(Mirdhu.hashu(-(2**64)))
print(Mirdhu.hashu(-(2**128)))
print(Mirdhu.hashu(-(10**100)))

print("\n--- COMPLEX ---")
print(Mirdhu.hashu(3 + 4j))
print(Mirdhu.hashu(4 + 3j))
print(Mirdhu.hashu(-3 + 4j))
print(Mirdhu.hashu(0 + 0j))
print(Mirdhu.hashu(42 + 0j))
print(Mirdhu.hashu(0 + 42j))

print("\n--- STRINGS ---")
print(Mirdhu.hashu("Megatron"))
print(Mirdhu.hashu("Optimus"))
print(Mirdhu.hashu("Starscream"))
print(Mirdhu.hashu("Soundwave"))
print(Mirdhu.hashu(""))
print(Mirdhu.hashu("AAAAAA"))
print(Mirdhu.hashu("123456789"))

print("\n--- ITERABLES ---")
print(Mirdhu.hashu(["A", "B", "C"]))
print(Mirdhu.hashu(("A", "B", "C")))
print(Mirdhu.hashu(["M", "E", "G", "A"]))
print(Mirdhu.hashu(("F", "2", "2")))

print("\n--- NESTED ITERABLES ---")
print(Mirdhu.hashu([["A", "B"], ["C", "D"]]))
print(Mirdhu.hashu(("AB", "CD")))
print(Mirdhu.hashu(["MEGATRON", "OPTIMUS"]))

print("\n--- BOOLEAN ---")
print(Mirdhu.hashu(True))
print(Mirdhu.hashu(False))'''