# rekursif: memanggil fungsi di dalam fungsi dirinya untuk menyelesaikan masalah

# basic case (kasus case) -> stack overflow
# recursive case 

# cth faktorial dengan rekursif

# base case: 0! = 1 -> 1! = 1
# recursive case: n! = n * (n-1)
def faktorial(n: int) -> int:
    if n == 0 or n == 1:
        return 1
    else:
        return n * faktorial(n-1)
    
print(faktorial(5))
# 5*4*3*2*1 = 120

# fibonacci dengan rekursif

# base case = fibonacci(0) = 0, jika 1 = 1
# recursive = fibonacci(n-1) + fibonacci(n-2)
def fibonacci(n: int) -> int:
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
    
print(fibonacci(6))

# ciri2
# 1. memanggil dirinya sendiri
# 2. base case: untuk mencegah infinite loop
# 3. splitting problem: memecah masalah besar menjadi kecil dan hasilnya digabungkan untuk menjadi solusi

# kelebihan
# 1. sederhana dan mudah
# 2. mengurangi kompleksitas algoritma

# kekurangan
# 1. konsumsi memori yang besar
# 2. bisa menjadi kurang efisien