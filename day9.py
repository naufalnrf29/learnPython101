print("\n")


print("="*25, "Kalkulator Sederhana", "="*25)

print("""
Program kalkulator sederhana : 
1. Tambah
2. Kurang
3. Kali
4. Bagi
""")

print("")

angka1 = int(input("Masukan bilangan pertama : "))
angka2 = int(input("Masukan bilangan kedua : "))
operator = input("Masukan operator matematika : ")

print("")

if operator == "1" or operator == "Tambah" : 
    hasil = angka1 + angka2
    print(f"{angka1} + {angka2} = ",hasil)
elif operator == "2" or operator == "Kurang" :
    hasil = angka1 - angka2
    print(f"{angka1} - {angka2} = ",hasil)
elif operator == "3" or operator == "Kali" :
    hasil = angka1 * angka2
    print(f"{angka1} x {angka2} = ",hasil)
elif operator == "4" or operator == "Bagi" :
    hasil = angka1 / angka2
    print(f"{angka1} / {angka2} = ",hasil)
else : 
    print("Mohon masukan inputan yang benar")

print("")
print("Program Selesai")
print("\n")