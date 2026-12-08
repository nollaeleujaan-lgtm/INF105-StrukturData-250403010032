# MODUL PRAKTIKUM 09

## Konstruksi Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

### Identitas Mahasiswa

- Nama: Nola Novita Eleujaan
- NIM: 250403010032
- Kelas: (B) Struktur Data
- Program Studi: Teknik Informatika
- Universitas: Universitas PGRI Kanjuruhan Malang

### Tujuan Praktikum

Praktikum ini bertujuan untuk:

1. Memahami konsep dan struktur data Binary Tree.
2. Membuat struktur Binary Tree menggunakan Python.
3. Memahami dan menerapkan algoritma DFS (Pre-Order, In-Order, dan Post-Order).
4. Menerapkan algoritma BFS (Level-Order Traversal) menggunakan Queue.
5. Memahami proses rekonstruksi Binary Tree berdasarkan urutan traversal.
6. Menerapkan Binary Tree dalam studi kasus perhitungan ukuran direktori.
7. Melakukan pengujian program menggunakan Unit Testing untuk memastikan setiap fungsi berjalan dengan benar.

### Pertanyaan Analisis 1: Kategori Binary Tree

Berdasarkan pohon Binary Tree yang telah dibangun, pohon tersebut tidak termasuk kategori Full, Complete, Perfect, maupun Skewed Binary Tree.

Alasan teknisnya adalah sebagai berikut:

1. **Full Binary Tree:** Tidak memenuhi kategori ini karena setiap simpul harus memiliki 0 atau 2 anak. Namun, simpul C hanya memiliki satu anak, yaitu F.

2. **Complete Binary Tree:** Tidak memenuhi kategori ini karena simpul F berada di posisi anak kanan C, sedangkan posisi anak kiri C kosong. Hal ini menyebabkan susunan simpul tidak terisi dari kiri ke kanan.

3. **Perfect Binary Tree:** Tidak memenuhi kategori ini karena setiap simpul internal harus memiliki dua anak dan semua daun berada pada tingkat yang sama. Pada pohon ini, simpul C hanya memiliki satu anak.

4. **Skewed Binary Tree:** Tidak memenuhi kategori ini karena pohon tidak membentuk satu jalur ke satu arah. Simpul A dan B memiliki dua anak.

Dengan demikian, pohon yang dibangun merupakan Binary Tree biasa yang tidak termasuk ke dalam empat kategori khusus tersebut.

### Pertanyaan Analisis 2 - Penerapan Post-Order Traversal

Algoritma Post-Order Traversal (Left, Right, Node) digunakan untuk menghitung total ukuran folder dan menghapus direktori karena proses dilakukan dari simpul anak terlebih dahulu, kemudian menuju simpul induk.

Dalam penghitungan ukuran folder, seluruh file dan subfolder harus dihitung terlebih dahulu sebelum hasilnya dijumlahkan ke folder induk. Contohnya, ukuran file dalam folder Dokumen dan Media dihitung terlebih dahulu, kemudian hasilnya dijumlahkan ke folder Root.

Begitu juga dalam penghapusan direktori, isi folder harus diproses atau dihapus terlebih dahulu sebelum folder induknya dihapus.

Dengan demikian, Post-Order lebih sesuai karena memproses struktur pohon dari bawah ke atas, berbeda dengan Pre-Order yang memproses simpul induk sebelum anak-anaknya.

### Pertanyaan Analisis 3 - Rekonstruksi Binary Tree

Pertanyaan: Mengapa kombinasi Pre-Order dan Post-Order saja belum cukup untuk membangun kembali sebuah Binary Tree secara unik? Apa peran In-Order dalam proses rekonstruksi tersebut?

Jawaban:

Kombinasi Pre-Order dan Post-Order belum cukup untuk membangun kembali sebuah Binary Tree secara unik karena kedua traversal tersebut tidak selalu memberikan informasi yang jelas mengenai posisi anak kiri dan anak kanan suatu node.

Sebagai contoh, terdapat dua kemungkinan struktur pohon berikut:

- Pohon pertama: A memiliki anak kiri B.
- Pohon kedua: A memiliki anak kanan B.
  Kedua struktur tersebut menghasilkan urutan Pre-Order yang sama, yaitu [A, B], dan Post-Order yang sama, yaitu [B, A].

Oleh karena itu, diperlukan In-Order untuk memberikan informasi tambahan mengenai posisi node. In-Order mengunjungi subtree kiri terlebih dahulu, kemudian root, dan terakhir subtree kanan. Dengan demikian, kombinasi Pre-Order dan In-Order dapat digunakan untuk merekonstruksi Binary Tree secara unik apabila setiap node memiliki nilai yang berbeda.

Kesimpulan: Pre-Order dan Post-Order saja tidak selalu cukup untuk merekonstruksi Binary Tree secara unik. In-Order berperan penting dalam menentukan posisi subtree kiri dan kanan sehingga struktur pohon dapat dibangun kembali dengan tepat.

### Pertanyaan Analisis 4 – Unit Testing

**Tujuan:**

Melakukan pengujian terhadap fungsi-fungsi Binary Tree untuk memastikan setiap metode berjalan dengan benar sesuai hasil yang diharapkan.

**Hasil Pengujian:**

Pengujian dilakukan menggunakan library `unittest` pada Python dengan menjalankan perintah:

```bash
python -m unittest -v test_praktikum_09.py
```

Berdasarkan hasil pengujian, diperoleh:

1. Pengujian BFS Traversal berhasil.
2. Pengujian DFS Traversal berhasil.
3. Pengujian perhitungan ukuran direktori berhasil.
4. Pengujian properti struktural berhasil.
5. Pengujian rekonstruksi Binary Tree berhasil.

**Kesimpulan:**

Berdasarkan hasil pengujian, seluruh 5 test berhasil dijalankan tanpa ditemukan kesalahan. Hal ini menunjukkan bahwa fungsi-fungsi Binary Tree yang telah dibuat berjalan sesuai dengan hasil yang diharapkan.

## Dokumentasi Hasil Praktikum

### 1. Hasil Eksekusi Program

![Hasil Program](hasil_program.png)

### 2. Hasil Unit Testing

![Hasil Unit Testing](hasil_unittest.png)
