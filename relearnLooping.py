print("")
print('='*30)
print('  Belajar Looping Dictionary ')
print('='*30)


listShiftLeader = {
    'NZ' : 'Nashwa Zahira',
    'AA' : 'Amelia Andani',
    'FP' : 'Feby Putri',
    'AR' : 'Annisa Ramadhani',
    'AP' : 'Aifa Putri Davina'
}


print("")
print("== Menggunakan GET")
for key in listShiftLeader :
    print(f"Inisial : {key}, Identitas : {listShiftLeader.get(key)}")

print("")
print("== Looping Biasa")
for key in listShiftLeader :
    print(f"Inisial : {key}, Identitas : {listShiftLeader[key]}")

print("")
print("== Menggunakan Values")
valuesSL = listShiftLeader.values()

for nama in valuesSL :
    print(nama)

print("")
print("== Menggunakan Items")
valuesSL = listShiftLeader.items()

for inisial, identitas in valuesSL :
    print(f"Inisial : {inisial}, Identitas : {identitas}")