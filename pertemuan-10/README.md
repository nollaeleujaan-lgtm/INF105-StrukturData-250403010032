# PRAKTIKUM 10 – BINARY SEARCH TREE DAN AVL ROTATION

## 1. Identitas Mahasiswa

- **Nama:** Nola Novita Eleujaan
- **NIM:** 250403010032
- **Kelas:** (B)

## 2. Tujuan Praktikum

1. Memahami implementasi Binary Search Tree (BST).
2. Menerapkan operasi insert, search, dan delete.
3. Memahami perbedaan Balanced BST dan Skewed BST.
4. Memahami simulasi rotasi AVL.
5. Melakukan pengujian program menggunakan unittest.

## 3. Hasil Implementasi Program

Program berhasil dijalankan menggunakan perintah:

```bash
python praktikum_10.py
```

Hasil program menunjukkan bahwa:

- Inorder Traversal menghasilkan data secara berurutan dari kecil ke besar.
- Operasi pencarian berhasil menemukan angka 40 dan tidak menemukan angka 99.
- Operasi penghapusan berhasil menguji tiga kasus, yaitu node tanpa anak, satu anak, dan dua anak.
- BST Balanced memiliki tinggi 2, sedangkan BST Skewed memiliki tinggi 6.
- Simulasi rotasi AVL berhasil dijalankan.

### Screenshot Hasil Program

![Hasil Program](hasil_program.png)

## 4. Hasil Pengujian Unit Testing

Pengujian dilakukan menggunakan perintah:

```bash
python -m unittest test_praktikum_10.py
```

Hasil pengujian menunjukkan bahwa seluruh lima pengujian berhasil dijalankan dengan status **OK**.

Lima pengujian tersebut meliputi:

1. Pengujian insert dan inorder traversal.
2. Pengujian search.
3. Pengujian delete untuk tiga kasus.
4. Pengujian tinggi Balanced dan Skewed BST.
5. Pengujian rotasi AVL.

### Screenshot Hasil Unit Testing

![Hasil Unit Testing](hasil_unittest.png)

## 5. Jawaban Pertanyaan Analisis

### Pertanyaan 1

**Mengapa operasi inorder_traversal() pada Binary Search Tree selalu menghasilkan urutan elemen dari kecil ke besar?**

Karena Binary Search Tree memiliki aturan bahwa nilai pada subtree kiri lebih kecil daripada nilai root, sedangkan nilai pada subtree kanan lebih besar daripada root. Inorder Traversal mengunjungi subtree kiri, root, kemudian subtree kanan. Dengan urutan tersebut, seluruh elemen akan ditampilkan dari nilai terkecil hingga terbesar, tanpa bergantung pada urutan data saat dimasukkan.

### Pertanyaan 2

**Di manakah letak In-Order Predecessor dan mengapa penggantian dengan salah satunya tetap menjaga properti BST?**

In-Order Predecessor terletak pada simpul dengan nilai terbesar di subtree kiri dari node yang akan dihapus. Penggantian menggunakan In-Order Successor maupun In-Order Predecessor tetap menjaga properti BST karena keduanya merupakan nilai terdekat yang sesuai dengan posisi node pengganti. Successor lebih besar dari seluruh nilai di subtree kiri dan lebih kecil dari nilai lain di subtree kanan. Sebaliknya, Predecessor lebih kecil dari seluruh nilai di subtree kanan dan lebih besar dari nilai lain di subtree kiri.

### Pertanyaan 3

**Mengapa std::map di C++ dan TreeMap di Java lebih memilih Red-Black Tree dibandingkan AVL Tree untuk penyimpanan key-value umum?**

Red-Black Tree memiliki keseimbangan yang cukup baik dengan proses penambahan dan penghapusan data yang relatif efisien. AVL Tree memiliki keseimbangan lebih ketat sehingga pencarian dapat sedikit lebih cepat, tetapi proses penyisipan dan penghapusan dapat membutuhkan lebih banyak rotasi. Untuk penyimpanan key-value umum, Red-Black Tree memberikan keseimbangan yang baik antara pencarian, penyisipan, dan penghapusan data.

## 6. Kesimpulan

Berdasarkan praktikum yang telah dilakukan, Binary Search Tree dapat digunakan untuk mengelola data secara terurut melalui operasi insert, search, dan delete. Bentuk pohon memengaruhi kinerja pencarian, terutama ketika pohon menjadi tidak seimbang. Simulasi rotasi AVL menunjukkan cara memperbaiki keseimbangan pohon. Seluruh lima pengujian unit testing berhasil dijalankan dengan status OK.
