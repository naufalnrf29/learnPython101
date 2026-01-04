
print("")
print("================ VARIABLE ================")
print("")
# Penulisan Varibale
a = 10
print(a) 

panjang = 1000
print("Panjang :", panjang)

nilai_10 = 10;
print(panjang + nilai_10)

a = 7
print(a)
b = a
print(b)

print("a =",a,"b = ",b,"Hasil =",a+b)

# Tipedata pada python

print("")
print("================ TIPE DATA ================")
print("")

# Integer (angka satuan)
data_integer = 8
print("data : ", data_integer, ", bertipe : ",type(data_integer))

# Float (angka koma)
data_float = 10.5
print(data_float, type(data_float))

# String 
data_string = "Nashwa Zahira"
print(data_string, type(data_string))

# Boolean
data_boolean = True
print(data_boolean, type(data_boolean))

# Komplek
data_kompleks = complex(5,6)
print(data_kompleks, type(data_kompleks))

from ctypes import c_double, c_char
data_c_double = c_double(10.5)
print(data_c_double, type(data_c_double))

print("")
print("================ CASTING TIPE DATA ================")
print("")


# Integer to All
angka = 1

toString = str(angka)
print(toString, type(toString))
toFloat = float(angka)
print(toFloat, type(toFloat))
toBool = bool(angka)
print(toBool, type(toBool))

print("")
# Float to All
koma = 9.9

toString = str(koma)
print(toString, type(toString))
toInt = int(koma)
print(toInt, type(toInt))
toBool = bool(koma)
print(toBool, type(toBool))

print("")
# Boolean to All
boolean = False

toString = str(boolean)
print(toString, type(toString))
toInt = int(boolean)
print(toInt, type(toInt))
toFloat = float(boolean)
print(toFloat, type(toFloat))

print("")
# String to All
string = '29'

toBool = bool(string)
print(toBool, type(toBool))
toInt = int(string)
print(toInt, type(toInt))
toFloat = float(string)
print(toFloat, type(toFloat))


# Get input from user
print("")
print("================ GET INPUT FROM USER ================")
print("")

# Semua hasil input akan berupa string
data = input("Inputkan nama anda : ")
print(data, type(data))

# Jika mau tipe data lain
data = int(input("Inputkan nama angka : "))
print(data, type(data))
data = float(input("Inputkan nama angka : "))
print(data, type(data))

# Khusus Bo'ol
data = bool(int(input("Masukan angka : ")))
print(data, type(data))


































