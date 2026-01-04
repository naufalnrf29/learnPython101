print("")
print("="*20, "Operasi List", "="*20)
print("")

dataAngka = [1,3,2,4,5,6,7,2,4,5]
dataNama = ["Naufal","Ginanda","Naufal","Ginanda","Karisma","Imani","Putri"]
print(f"Data Angka {dataAngka}")


# Menghitung seluruh data
jumlahData = len(dataAngka)
print(f"Menghitung seluruh data {jumlahData}")

jumlahData4 = dataAngka.count(4)
print(f"Angka 4 pada variable dataAngka adalah {jumlahData4}")

jumlahDataGinanda = dataNama.count("Ginanda")
print(f"Kata Ginanda pada dataNama ada {jumlahDataGinanda}")

letakKarisma = dataNama.index("Karisma")
print(f"Kata Karisma ada di index {letakKarisma}")

# Mengurutkan data
dataAngka.sort()
print(f"Data setelah diurutkan : {dataAngka}") 

dataNama.sort()
print(f"Data setelah diurutkan : {dataNama}") 

# Mengurutkan tapi dibalik
dataAngka.reverse()
print(f"Data setelah direverse : {dataAngka}") 
