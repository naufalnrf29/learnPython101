# Operasi

print("")
print("="*20, " List ", "="*20)
print("")

data = ["Ucup", "Otong", "Dudung"]
dataPer = ["Jaenab","Suranti","Dina"]

# Mengambil data dari list
print(f"Index ke 0 adalah {data[0]}")

print(f"Index terakhir / {len(data)-1} adalah {data[len(data)-1]}")

# Mengambil info jumlah
panjangData = len(data)
print(f"Panjang data adalah {panjangData}")

# Manipulasi data list
print(f"Data sebelum ditambah {data}")

data.insert(0,"Asep")
print(f"Data sesudah ditambah {data}")

data.append("Muslim")
print(f"Data sesudah ditambah {data}")


data.extend(dataPer)
print(data)

# Merubah data
data[1] = "Michael"
print(f"New Data {data}")

# Remove data
data.remove("Michael")
print(f"Data di hapus {data}")

data.pop()

newData = data
print(f"Final data : {newData}")







print("")