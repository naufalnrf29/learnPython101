print("")
print("="*20, " List ", "="*20)
print("")


data_0 = [1,2]
data_1 = [3,4]

data_2d = [data_0,data_1,10]
data_2d_copy = data_2d.copy()

# print(f"{data_2d[0][0]}")

data_2d[1][0] = 5
data_2d[2] = 9

# print(f"Data real {hex(id(data_2d[0]))}") 
# print(f"Isi data {data_2d}")
# print(f"Data copy {hex(id(data_2d_copy[0]))}")
# print(f"Isi data {data_2d_copy}")



from copy import deepcopy

data_2d = [data_0,data_1,10]
data_2d_copy = data_2d.copy()
data_2d_deepcopy = deepcopy(data_2d)

data_2d[1][0] = 30

print(f"Data real {hex(id(data_2d[0]))}")
print(f"Isi data {data_2d}")
print(f"Data copy {hex(id(data_2d_copy[0]))}")
print(f"Isi data {data_2d_copy}")
print(f"Data deepcopy {hex(id(data_2d_deepcopy[0]))}")
print(f"Isi data {data_2d_deepcopy}")

print("")
print("="*20, " Akhir Program ", "="*20)