# Teknik duplikat List

print("")
print("="*20, " List ", "="*20)
print("")

dataA = ["Asep","Dudung","Adel"]
# print(dataA)

dataB = dataA
# print(dataB)

dataA[1] = "Michael"
# dataB.sort()




dataC = dataA.copy()

dataA[0] = "Satria"
dataC[1] = "Dudung"


print(dataA)
print(dataB)
print(dataC)



print(hex(id(dataA)))
print(hex(id(dataB)))
print(hex(id(dataC)))





























print("")