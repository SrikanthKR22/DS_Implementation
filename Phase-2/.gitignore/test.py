value = 1267650600228229401496703205376
hash_value = 0
itero_index = 1
sign = -1 if value < 0 else 1
width = 2 ** 32 #Width Limiter set to 32bits
while value not in range(-width, width+1):
    hash_value += (value%10) * ((-16) ** (itero_index%5))
    itero_index += 1
    value //= 10
print(hash_value)