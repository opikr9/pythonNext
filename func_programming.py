def tambah(angka1: int, angka2: int) -> int:
    return angka1 + angka2

def kali(angka1: int, angka2: int) -> int:
    return angka1 * angka2

hasil_tambah = tambah(9, 5)
print(hasil_tambah)

def func_argumen(func, angka1: int, angka2: int) -> int:
    return func(angka1, angka2)

hasil_argumen = func_argumen(kali, 9,8)
print(hasil_argumen)