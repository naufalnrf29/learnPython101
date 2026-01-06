import datetime


mahasiswa1 = {
    'nama' : 'Jhone Doe',
    'nim' : '21122105',
    'sksLulus' : 130,
    'beasiswa' : False,
    'tanggalLahir' : datetime.datetime(2003,11,29)
}
mahasiswa2 = {
    'nama' : 'Ellizabet Warrent',
    'nim' : '21122106',
    'sksLulus' : 130,
    'beasiswa' : True,
    'tanggalLahir' : datetime.datetime(2003,3,15)
}
mahasiswa3 = {
    'nama' : 'Ralos Kabm',
    'nim' : '21122107',
    'sksLulus' : 130,
    'beasiswa' : True,
    'tanggalLahir' : datetime.datetime(2005,1,15)
}

seluruhMahasiswa = {
    'MAH001':mahasiswa1,
    'MAH002':mahasiswa2,
    'MAH003':mahasiswa3
}


print("")
print(50*"=")
print(18*" ","Dictionary")
print(50*"=")
print("")


# for i in mahasiswa3:
#     print(i,mahasiswa3[i])


for mahasiswa in seluruhMahasiswa:
    key = mahasiswa
    nama = seluruhMahasiswa[key]['nama']
    nim = seluruhMahasiswa[key]['nim']
    sksLulus = seluruhMahasiswa[key]['sksLulus']
    beasiswa = seluruhMahasiswa[key]['beasiswa']
    tanggalLahir = seluruhMahasiswa[key]['tanggalLahir']


    print(key, nama, nim, sksLulus, beasiswa,tanggalLahir)




print("")