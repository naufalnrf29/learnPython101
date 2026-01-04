print("======NOT======")
a = True
b = not a

print(a)
print(b)
print("")

print("======OR======")
# Jika salah satu True hasilnya True
a = True
b = True
c = a or b
print("a or b = ", c)

a = True
b = False
c = a or b
print("")
print("a or b = ", c)

a = False 
b = True
c = a or b
print("")
print("a or b = ", c)

a = False
b = False
c = a or b
print("")
print("a or b = ", c)
print("")

print("======AND======")
# Keduanya harus bernilai True apabila ingin hasilnya bernilai true
a = True
b = True
c = a and b
print("a and b = ", c)

a = True
b = False
c = a and b
print("")
print("a and b = ", c)

a = False 
b = True
c = a and b
print("")
print("a and b = ", c)

a = False
b = False
c = a and b
print("")
print("a and b = ", c)

print("======XOR======")
# Akan true jika salah satu true
a = True
b = True
c = a ^ b
print("a xor b = ", c)

a = True
b = False
c = a ^ b
print("")
print("a xor b = ", c)

a = False 
b = True
c = a ^ b
print("")
print("a xor b = ", c)

a = False
b = False
c = a ^ b
print("")
print("a xor b = ", c)
print("")





