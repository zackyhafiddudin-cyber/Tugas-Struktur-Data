import sys

# Data yang akan dibandingkan
angka_int = 100
angka_float = 100.0
data_list = [100]
data_tuple = (100,)

# Menghitung ukuran memori
mem_int = sys.getsizeof(angka_int)
mem_float = sys.getsizeof(angka_float)
mem_list = sys.getsizeof(data_list)
mem_tuple = sys.getsizeof(data_tuple)

print("=== PERBANDINGAN PENGGUNAAN MEMORI ===\n")

print(f"Integer : {angka_int}")
print(f"Ukuran  : {mem_int} bytes\n")

print(f"Float   : {angka_float}")
print(f"Ukuran  : {mem_float} bytes\n")

print(f"List    : {data_list}")
print(f"Ukuran  : {mem_list} bytes\n")

print(f"Tuple   : {data_tuple}")
print(f"Ukuran  : {mem_tuple} bytes\n")

print("=== ANALISIS ===")
print(f"List lebih besar dari Integer sebesar : {mem_list - mem_int} bytes")
print(f"Tuple lebih hemat dari List sebesar   : {mem_list - mem_tuple} bytes")