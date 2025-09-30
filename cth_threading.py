import threading

# normal
# def contoh_1() -> None:
#     for i in range(5):
#         print(f"Contoh {i} - Iterasi {i}")

# thread = threading.Thread(target=contoh_1)
# thread.start()
# thread.join()

# dengan oop
# class contoh_2(threading.Thread):
#     def run(self) -> None:
#         for i in range(10):
#             print(i)

# thread = contoh_2()
# thread.start()
# thread.join()

# hanya bisa diakses oleh 1 threading
# lock = threading.Lock()

# def contoh_3() -> None:
#     with lock:
#         pass

# thread = threading.Thread(target=contoh_3)
# thread.start()
# thread.join()

# global interpreter lock (GIL)
import multiprocessing

def worker() -> None:
    print("work")

if __name__ == "__main__":
    proses = multiprocessing.Process(target=worker)
    proses.start()
    proses.join()