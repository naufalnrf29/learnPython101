# import datetime as dt

# hari_ini = dt.date.today()
# # print(hari_ini)

# # tanggal = int(input("Masukan tanggal kelahiran : "))
# # bulan = int(input("Maskan bulan kelahiran  : "))
# # tahun = int(input("Masukan tahun kelahiran : "))

# dob = dt.date(2003, 11, 29)
# print(dob, type(dob))
# print(f"Hari kelahiran kamu adalah hari {dob:%A}")

# umurHari = dt.date.today() - dob
# print(f"Umur kamu dalam hari saat ini adalah {umurHari}")

# umurTahun = umurHari.days // 365
# print(umurTahun)

# hariIni = dt.date.today()
# print(f"{hariIni:%A}")

# Control Flow

# print("\n")
# nama = input("Masukan nama kamu : ")

# if nama == "Naufal" : 
#     print("Welcome Back my soldier")
#     print("Time to make a greatest comeback")
# else : 
#     print("Who the fuck are you ?")

# print(10*"=")
# print("Akhir Program")


username = input("Username : ")
pswd = input("Password : ")

if username == "creatorfall" and pswd == "naufalsup29" : 
    print(f"Selamat datang {username.title()}")
elif username == "julieta" and pswd == "syifamaharani"  : 
    print(f"Selamat datang {username.title()}")
else : 
    print(f"Sorry {username} kamu bukan siapa siapa")































