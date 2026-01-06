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


# Umume copy
ls = leaderShift.copy()

leaderShift["AF"] = "Afivah Nur"

print(f"Leader Shift : {leaderShift}")
print(f"LS : {ls}")

print("")

# Pop (Ambil berdasarkan key)
lsFavorit = leaderShift.pop("WR")
print(lsFavorit)
print(leaderShift)

print("")
dataTerakhir = leaderShift.popitem()
print(dataTerakhir)
print(leaderShift)

print("")


# Data terakhir

listKepo = ['Naufal','Nur','Fanani']
data_terakhir = listKepo.pop()

print(listKepo)
print(data_terakhir)












print("")
