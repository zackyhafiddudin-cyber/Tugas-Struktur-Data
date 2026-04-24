# Contoh perbedaan antara referensi dan copy list

a = [10, 20, 30]
b = a            # b hanya referensi ke a (alamat sama)
c = a.copy()     # c adalah salinan baru (alamat beda)

print("=== Sebelum diubah ===")
print(f"List a: {a}")
print(f"List b (referensi): {b}")
print(f"List c (copy): {c}\n")

# Mengubah isi list a
a[1] = 99

print("=== Setelah a diubah (a[1] = 99) ===")
print(f"List a: {a}")
print(f"List b (ikut berubah karena referensi): {b}")
print(f"List c (tidak berubah karena copy): {c}\n")

print("=== Pengecekan Alamat Memori ===")
print(f"Alamat memori a: {id(a)}")
print(f"Alamat memori b: {id(b)}")
print(f"Alamat memori c: {id(c)}")