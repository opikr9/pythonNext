# regular expression

# karakter literal
# 'a','b','A','1'

# meta character
# '*','^','$',',','?','[]','{}'

# class character : mengelompokan sebuah karakter dalam kurung
# [abcde]

# jangkauan karakter
# ['a-z']

# character escape
# \ => \, mencocokan character

# anchor
# '^' <= "awal string" '$' <= "akhir string"

# group and captuoring
# () <= (abc) <- dicapture sebagai grup abc

import re

# pola_regex = re.compile(r"\d") mengkompilasi pola regex menjadi object
# print(pola_regex)

# hasil = re.match(r"\d+", "123abc") mencocokan pola regex pada awal string
# print(hasil.group())

# hasil = re.search(r"\d+", "abcdef123def") #mencari pola regex di seluruh string
# print(hasil.group())

# mengembalikan semua kecocokan pola regex sebagai list
# hasil = re.findall(r"\d+", "abcd123efg456hij789")
# print(hasil)

# mengembalikan sebuah regex sebagi iterator dalam sebuah string
# hasil = re.finditer(r"\d+", "abc1234def456")
# for match in hasil:
#     print(match.group())

# mengganti kecocokan regex dengan string yang diberikan
# hasil = re.sub(r"\d+", "X", "abcd12345efgh67890")
# print(hasil)

# cth cocokan alamat email
# pola = r"^[a-zA-z0-9._%+=]+@[a-zA-Z0-9.-]+\.[a-zA-z]{2,}$"
# cth_email = "saya@belajar.id"
# cth_email = "saya@belajar.i"

# if re.match(pola, cth_email):
#     print("email valid")
# else:
#     print("email tidak valid")

# mengganti text
teks = "indonesia beragam suku"
hasil = re.sub(r"suku", "budaya", teks)
print(hasil)
print(teks)