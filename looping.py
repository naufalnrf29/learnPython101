# Looping in Dictionary

leaderShift = {
    "WR" : "Wirandagi",
    "AF" : "Nur Afivah",
    "NN" : "Nanang",
    "FP" : "Fallah Permana",
    "KY" : "Khairin Yugha"
}



print("")
print(50*"=")
print(18*" ","Dictionary")
print(50*"=")
print("")



# Looping Biasa
for key in leaderShift:
    print(leaderShift.get(key))

print("")

# Looping value
values = leaderShift.values()
for nama in values:
    print(nama)

print("")

# Looping item

items = leaderShift.items()
for key,value in items:
    print(f"Key : {key}, Value : {value}")














print("")
