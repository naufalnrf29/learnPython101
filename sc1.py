import datetime
import os
import string
import random

# dataMahasiswa harus ada DI LUAR loop
dataMahasiswa = {}

mahasiswa_template = {
    'nama': 'nama',
    'nim': '00000000',
    'sksLulus': 0,
    'lahir': datetime.datetime(1111, 11, 1)
}

while True:

    os.system("cls")   # kalau pakai Windows

    print("\n" + "="*50)
    print(" " * 18 + "Study case 1")
    print("="*50 + "\n")

    # gunakan .copy() AGAR TEMPLATE TIDAK SHARE VALUE
    mahasiswa = mahasiswa_template.copy()

    mahasiswa['nama'] = input('Masukkan nama mahasiswa : ')
    mahasiswa['nim'] = input('Masukkan NIM mahasiswa : ')
    mahasiswa['sksLulus'] = int(input('Masukkan SKS lulus mahasiswa : '))

    tahun = int(input('Masukkan tahun lahir : '))
    bulan = int(input('Masukkan bulan lahir : '))
    tanggal = int(input('Masukkan tanggal lahir : '))

    mahasiswa['lahir'] = datetime.datetime(tahun, bulan, tanggal)

    KEY = ''.join(random.choice(string.ascii_uppercase) for i in range(6))
    dataMahasiswa[KEY] = mahasiswa

    print(f"\n{'KEY':<6} {'NAMA':<17} {'NIM':<12} {'SKS':<5} {'TANGGAL LAHIR'}")
    print("="*60)

    for key, mhs in dataMahasiswa.items():
        print(f"{key:<6} {mhs['nama']:<17} {mhs['nim']:<12} {mhs['sksLulus']:<5} {mhs['lahir'].strftime('%d-%m-%Y')}")

    lanjut = input("\nMau lanjut? (y/n): ")
    if lanjut == 'n':
        break
