# __iter__() return objek sendiri
# __next__(return) elemen berikutnya

data: list = [2,5,7,3,9,4,6]
iterasi = iter(data)

print(next(iterasi))
print(next(iterasi))
print(next(iterasi))

class genap:

    def __init__(self, max) -> None:
        self.max = max
        self.nilai = 0

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.nilai > self.max:
            raise StopIteration
        else:
            self.nilai += 2
            return self.nilai - 2
        
angka_genap = genap(9)
for gan in angka_genap:
    print(gan)