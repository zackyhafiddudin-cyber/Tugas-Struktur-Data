import time
import random

# ===============================
# Fungsi A (O(n^2)) - Nested Loop
# ===============================
def duplikat_nested(arr):
    hasil = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j] and arr[i] not in hasil:
                hasil.append(arr[i])
    return hasil


# ===============================
# Fungsi B (O(n)) - Menggunakan Set
# ===============================
def duplikat_set(arr):
    seen = set()
    hasil = set()

    for item in arr:
        if item in seen:
            hasil.add(item)
        else:
            seen.add(item)

    return list(hasil)


# ===============================
# Fungsi untuk uji waktu
# ===============================
def test_waktu(n):
    data = [random.randint(1, 100) for _ in range(n)]

    # Fungsi A
    start = time.time()
    duplikat_nested(data)
    end = time.time()
    waktu_a = end - start

    # Fungsi B
    start = time.time()
    duplikat_set(data)
    end = time.time()
    waktu_b = end - start

    return waktu_a, waktu_b


# ===============================
# Pengujian
# ===============================
ukuran = [100, 1000, 10000]

for n in ukuran:
    a, b = test_waktu(n)
    print(f"n = {n}")
    print(f"Fungsi A (O(n^2)) : {a:.6f} detik")
    print(f"Fungsi B (O(n))   : {b:.6f} detik")
    print("-" * 30)