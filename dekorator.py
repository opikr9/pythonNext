# dekorator adalah membuat fungsi dalam suatu object yg sudah ada tanpa mengganggu objectnya

def dekorator(argumen):
    def wrapper(*args):
        print("Mulai...")
        hasil = argumen(*args)
        print("Selesai...")
        return hasil
    return wrapper

def hitung_rata2(*angka):
    return sum(angka) / len(angka)

print(hitung_rata2(4,7,3))