data_dictionary = {
    "NF" : "Naufal Nur Fanani",
    "NZ" : "Nashwa Zahira",
    "NA" : "Nur Afivah"
}

print("")
print(50*"=")
print(18*" ","Dictionary")
print(50*"=")
print("")



# Operator pada dictionary
panjang = len(data_dictionary)
print(f"Pajang Dictionary : {panjang}")

# Chekkey
key = "ZT"
chekkey = key in data_dictionary
print(f"Apakah {key} ada di data_dictionary : {chekkey}")

# Akses Value
print(data_dictionary.get("NF")) # Sama kaya pakek key, cuman ini lebih spesifik. Apabila value tidak ditemukan tidak medapatkan pesan eror
print(data_dictionary.get("TR"))
print(data_dictionary.get("TR","Unavailable"))

# Update Dictionary 
data_dictionary["NF"] = "Naufal Fanani"
print(data_dictionary.get("NF"))
data_dictionary.update({"NF":"Naufal Nur Fanani"})
print(data_dictionary.get("NF"))

# Add Dictionary
data_dictionary.update({"ES" : "Erinia Selviyani"})
print(data_dictionary)

# Delete Data
del data_dictionary["NA"]
print(data_dictionary)














print("")
