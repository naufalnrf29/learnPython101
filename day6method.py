# 1. Case
# Upper
namaLengkap = "erinia selviyani"
upperCase = namaLengkap.upper()
print(upperCase)
# Lower
lowerCase = upperCase.lower()
print(lowerCase)
# Chek
chekingString = str(lowerCase.islower())

print(str(chekingString))

namaLengkap = "julieta syifa".title()
print(namaLengkap)


# 2. startswith & endswith
namaLengkap = "Naufal Nur Fanani".startswith("Naufal")
print(namaLengkap)
namaLengkap = "Naufal Nur Fanani".endswith("Fanani")
print(namaLengkap)


# 3. Join & Split
pisah = ['aku','sayang','kamu']
gabungan = " ".join(pisah)
print(pisah)
print(gabungan)

pisah = gabungan.split(" ")
print(pisah)

# 4. Alokasi Karakter
nama = "Naufal".center(20,"=")
print(nama)