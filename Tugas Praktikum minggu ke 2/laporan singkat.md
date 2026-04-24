✅ Penjelasan

Pengujian dilakukan dengan membandingkan dua algoritma pencarian duplikat pada list dengan ukuran data yang berbeda, yaitu 100, 1.000, dan 10.000 elemen.

Fungsi A menggunakan metode nested loop yang memiliki kompleksitas waktu O(n²), sehingga waktu eksekusinya meningkat sangat signifikan seiring bertambahnya jumlah data.

Sedangkan Fungsi B menggunakan struktur data set yang memiliki kompleksitas O(n), sehingga lebih efisien karena hanya melakukan satu kali perulangan.

⸻

✅ Analisis

Dari hasil pengujian, terlihat bahwa:
	•	Fungsi A menjadi sangat lambat pada data besar
	•	Fungsi B tetap cepat meskipun jumlah data meningkat

Hal ini terjadi karena:
	•	O(n²) → pertumbuhan waktu sangat cepat
	•	O(n) → pertumbuhan waktu linear (lebih stabil)

⸻

✅ Kesimpulan

Algoritma dengan kompleksitas O(n) jauh lebih efisien dibandingkan O(n²), terutama ketika digunakan pada data dalam jumlah besar. Oleh karena itu, pemilihan algoritma sangat penting dalam pengolahan data agar sistem tetap optimal.