# Operasi dan manipulasi string

# 1. Menyambung string (Concatenate)
nama_depan = "Julieta"
nama_belakang = "Syifa Maharani"

nama_lengkap = nama_depan +" "+ nama_belakang
print("\n")
print(nama_lengkap)
print("\n")

# 2.  Menghitung panjang string
panjang = len(nama_lengkap)
print(panjang)

# 3.  Cek komponen
status = "Panjang dari nama " + nama_lengkap + " adalah " + str(panjang) + " kata"
print(status)
d = "Julieta"

# IN
newStatus = d in status
print("Apakah kata : ", d," ada di status ? ", newStatus)
# NOT IN
newStatus = d not in status
print("Apakah kata : ", d," ada di status ? ", newStatus)

# 4. Mengulang String
print("wk"*10)

# 5. Indexing
print("Index ke- 0 ", nama_lengkap[0])
print(nama_lengkap[8:13])
print(nama_lengkap[0:len(nama_lengkap):2])

print(min(nama_lengkap))
print(max(nama_lengkap))

# 6. Operator dalam bentuk method
nama_lengkap = "Erinia Selviyani"
jumlahNl = nama_lengkap.count("a")
print(jumlahNl)



















































