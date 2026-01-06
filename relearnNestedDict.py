import datetime


print("")
print('='*30)
print('  Belajar Nested Dictionary ')
print('='*30)

mahasiswi1 = {
    'nim' : 21122100,
    'nama' : 'Nashwa Zahira',
    'prodi' : 'Kedokteran',
    'angkatan' : '2023',
    'tampatLahir' : 'Padang',
    'tanggalLahir' : datetime.datetime(2005,2,3)
}
mahasiswi2 = {
    'nim' : 21122101,
    'nama' : 'Aifa Putri Davina',
    'prodi' : 'Kedokteran',
    'angkatan' : '2023',
    'tampatLahir' : 'Klaten',
    'tanggalLahir' : datetime.datetime(2005,3,3)
}
mahasiswi3 = {
    'nim' : 21122100,
    'nama' : 'Amelia Andani',
    'prodi' : 'Administrasi Bisnis',
    'angkatan' : '2021',
    'tampatLahir' : 'Semarang',
    'tanggalLahir' : datetime.datetime(2005,4,3)
}

nestedMahsiswi = {
    'M001' : mahasiswi1,
    'M002' : mahasiswi2,
    'M003' : mahasiswi3
}

for key in nestedMahsiswi :
    print(nestedMahsiswi[key]['nim'])
    print(nestedMahsiswi[key]['nama'])
    print(nestedMahsiswi[key]['prodi'])
    print(nestedMahsiswi[key]['angkatan'])
    print(nestedMahsiswi[key]['tampatLahir'])
    print(nestedMahsiswi[key]['tanggalLahir'])
    print("")


