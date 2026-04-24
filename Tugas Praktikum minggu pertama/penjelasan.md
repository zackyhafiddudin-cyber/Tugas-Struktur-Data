### 1. Mengubah isi dari List a, maka List b akan ikut berubah.
b = a → tidak membuat list baru, cuma nunjuk ke list yang sama
c = a.copy() → membuat list baru dengan isi yang sama
Makanya:
ubah a → b ikut berubah
tapi c tidak ikut berubah
id() dipakai buat lihat alamat memori:
a dan b → sama
c → beda
### 2. Integer → paling kecil karena cuma simpan 1 nilai
Float → lebih besar karena format desimal
List → besar karena:
bisa berubah (mutable)
simpan struktur tambahan
Tuple → lebih hemat dari list karena:
tidak bisa diubah (immutable)