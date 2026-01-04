# Program List Buku

# listBuku = []

# while True :
#     judulBuku = input("Masukan nama buku : ")
#     penulis = input("Masukan nama penulis : ")

#     daftarBuku = [judulBuku, penulis]
#     listBuku.append(daftarBuku)

#     for buku in listBuku:
#         print(f"{buku[0],buku[1]}")


# daftarNamaSiswa = ['Naufal', 'Nur', 'Fanani', 'Erinia', 'Selviyani']

# for index, nama in enumerate(daftarNamaSiswa) :
#     print(f"Siswa ke {index+1} bernama {nama}")

# databaseBuku = []
# banyakBukuMasuk = int(input("Berapa banyak buku yang akan dimasukan : "))

# for i in range(banyakBukuMasuk):
#     judulBuku = input("Masukan judul buku : ")
#     namaPenulis = input("Masukan nama penulis : ")
#     dataBuku = [judulBuku,namaPenulis]
#     databaseBuku.append(dataBuku)

# for buku in databaseBuku :
#     print(f"Judul Buku : {buku[0]}, Penulis Buku : {buku[1]}")

angka = [4, 7, 1, 9, 2, 10, 3]

angkaTerkecil = min(angka)
angkaTerbesar = max(angka)

print(angkaTerbesar)
print(angkaTerkecil)

jumlah = sum(angka)

angkaAnu = len(angka)
print(angkaAnu)
print(jumlah)