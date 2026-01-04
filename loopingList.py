# Looping List

# For loop
kumpulanAngka = [4,3,2,5,6,1]

for angka in kumpulanAngka:
    print(f"Angka : {angka}")


print("")

mahasiswi = ["Erinia Selviyani", "Salwa Nurussyifa", "Ginanda Karisma Imani Putri", "Julieta Syifa Maharani"]

for nama in mahasiswi:
    print(f"Nama : {nama}")

print("")

# For Loop + range
kumpulanAngka = [14,13,12,15,16,11]
panjang = len(kumpulanAngka)

for i in range(panjang):
    print(f"Angka : {kumpulanAngka[i]}")



print("")
print("While Loop")
i = 0
# While Loop
while i < panjang:
    print(f"Angka : {kumpulanAngka[i]}")
    i += 1


print("")
print("List Compe")

[print(nama) for nama in mahasiswi]

print("")
print("Enum")

kumpulanAngka = [1,7,5,2,6,8]

for index, angka in enumerate(kumpulanAngka) :
    print(f"Index : {index} Angka : {angka}")
    