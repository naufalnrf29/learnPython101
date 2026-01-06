# Liblary
import datetime


print("")
print('='*35)
print('  Belajar Nested Dictionary input ')
print('='*35)

dataMahasiswa = []
jumlahDimasukan = int(input("Masukan jumlah mahasiswa yang akan diinputkan datanya : "))

for i in range(jumlahDimasukan) :
    mahasiswa = {
        "nama": "",
        "nim": "",
        "sks" : 0,
        "beasiswa" : False,
        "tanggalLahir" : None
    }

    for key in mahasiswa :
     if key == "nama" :
        mahasiswa["nama"] = input("Masukan nama kamu : ")
     elif key == "nim" :
        mahasiswa["nim"] = input("Masukan nim kamu : ")
     elif key == "sks" :
        mahasiswa["sks"] = int(input("Masukan jumlah SKS diambil : "))
     elif key == "beasiswa" :
        mahasiswa["beasiswa"] = bool(input("Beasiswa (True/False) : "))
     elif key == "tanggalLahir" :
        tahun = int(input("Masukan tahun lahir : "))
        bulan = int(input("Masukan bulan lahir : "))
        tanggal = int(input("Masukan tanggal lahir : "))
        mahasiswa["tanggalLahir"] = datetime.datetime(tahun, bulan, tanggal)
        print("")
    
    dataMahasiswa.append(mahasiswa)
    










    

print(dataMahasiswa)









































