# # menyimpan pasangan sebuah key, value: for pencarian, penyisipan, dan penghapusan elemen
# # menerima key sbg input dan return sebuah index di dalam tempat nilai yg sesuai dengan key yg disimpan di dalam array

# # 1. chaining
#     # setiap elemen array adalah sebuah linked list
#     # jika tabrakan, elemen baru akan ditambahkan
#     # ke linked list

# # open addressing
#     # jika terjadi tabrakan, hash table/map akan mencari
#     # index lain yg kosong untuk menyimpan key, value

# hash_table_var: dict = {}

# hash_table_var["nama"]: str = "Iva"
# hash_table_var["umur"]: int = 23
# hash_table_var["tinggal"]: str = "pwt"

# # hapus dict dengan key
# del hash_table_var["umur"]

# hash_table_var["jobdesk"]: str = "apoteker"

# for kunci, value in hash_table_var.items():
#     print(f"{kunci}: {value}")

class hash_table:
    def __init__(self) -> None:
        self.table = [[] for i in range(10)]

    def fungsi_hash(self, key):
        return hash(key) % len(self.table)
    
    def masukan(self, key, value):
        index = self.fungsi_hash(key)
        for dp in self.table[index]:
            if dp[0] == key:
                self.table[index].remove(dp)
                break
        self.table[index].append((key, value))

    def retrieve(self, key):
        index = self.fungsi_hash(key)
        for kv in self.table[index]:
            if kv[0] == key:
                # self.table[index].remove(kv)
                # return True
                return kv[1]
            return None
    
    def hapus(self, key):
        index = self.fungsi_hash(key)
        for kv in self.table[index]:
            if kv[0] == key:
                self.table[index].remove(kv)
                return True

hash_table_panggil = hash_table()
hash_table_panggil.masukan("nama", "unknown")
hash_table_panggil.masukan("umur", 17)
hash_table_panggil.masukan("pendidikan", "smk")

print(hash_table_panggil.retrieve("nama"))
print(hash_table_panggil.retrieve("pendidikan"))

hash_table_panggil.hapus("umur")
print(hash_table_panggil.retrieve("umur"))