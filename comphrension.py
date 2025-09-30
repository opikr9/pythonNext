bilangan = [9,3,6,2,1,8,4]
nested: list[list[int]] = [[1,2,3], [4,5,6], [7,8,9]]

contoh1: list = [angka*9 for angka in bilangan]
print(contoh1)

contoh2 = list = [angka for angka in range(1,20)]
print(contoh2)

contoh3 = [angka for baris in nested for angka in baris]
print(contoh3)