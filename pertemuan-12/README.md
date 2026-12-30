# LAPORAN PRAKTIKUM 12

## STRUKTUR DATA – BINARY HEAP DAN PRIORITY QUEUE

### Identitas Mahasiswa

- **Nama:** Nola Novita Eleujaan
- **NIM:** 250403010032
- **Mata Kuliah:** Struktur Data
- **Program Studi:** Teknik Informatika
- **Universitas:** Universitas PGRI Kanjuruhan Malang

---

## Tujuan Praktikum

1. Memahami konsep Binary Heap.
2. Mengimplementasikan MinHeap dan MaxHeap menggunakan array.
3. Memahami proses Heapify Up dan Heapify Down.
4. Mengimplementasikan Heap Sort.
5. Mengimplementasikan ADT Priority Queue untuk simulasi penjadwalan CPU.
6. Melakukan pengujian program menggunakan Unit Testing.

## Tugas 1: Implementasi MinHeap

MinHeap merupakan struktur data berbentuk Binary Heap yang memiliki nilai terkecil pada root atau indeks 0.

Operasi yang diimplementasikan:

- `insert()`: menambahkan elemen.
- `peek()`: melihat elemen terkecil.
- `extract_min()`: mengambil dan menghapus elemen terkecil.
- `_heapify_up()`: memperbaiki struktur heap ke arah root.
- `_heapify_down()`: memperbaiki struktur heap ke arah bawah.

## Tugas 2: Implementasi MaxHeap dan Heap Sort

MaxHeap merupakan Binary Heap yang memiliki nilai terbesar pada root.

Operasi yang diimplementasikan:

- `insert()`: menambahkan elemen.
- `extract_max()`: mengambil dan menghapus elemen terbesar.
- `_heapify_up()`: menjaga nilai terbesar tetap berada pada posisi root.
- `_heapify_down()`: memperbaiki struktur heap setelah penghapusan.

Heap Sort menggunakan MinHeap untuk mengurutkan data dari nilai terkecil hingga terbesar.

### Hasil Heap Sort

Data awal:

`[38, 27, 43, 3, 9, 82, 10]`

Hasil pengurutan:

`[3, 9, 10, 27, 38, 43, 82]`

## Tugas 3: CPU Task Scheduling

TaskPriorityQueue digunakan untuk mengatur urutan eksekusi tugas berdasarkan tingkat prioritas.

Angka prioritas yang lebih kecil menunjukkan tingkat kepentingan yang lebih tinggi.

Jika terdapat dua tugas dengan prioritas sama, tugas yang masuk lebih dahulu akan diproses terlebih dahulu menggunakan counter sebagai penentu urutan FIFO.

### Hasil Penjadwalan CPU

1. Prioritas 1: Interrupt Keyboard
2. Prioritas 1: Handle Memory Fault
3. Prioritas 2: Render Frame UI
4. Prioritas 3: Compile Kode User
5. Prioritas 5: Update Antivirus

## Tugas 4: Unit Testing

Pengujian dilakukan menggunakan modul `unittest`.

Perintah untuk menjalankan pengujian:

```bash
python -m unittest -v test_praktikum_12.py
```

Pengujian mencakup:

1. MinHeap Operations.
2. MaxHeap Operations.
3. Heap Sort Ascending.
4. Priority Queue Tie Breaker.

**Hasil pengujian: 4 tests passed (OK).**

## Analisis Praktikum

### Analisis 1: Perbedaan MinHeap dan MaxHeap

MinHeap memiliki nilai terkecil pada root, sedangkan MaxHeap memiliki nilai terbesar pada root. Keduanya menggunakan prinsip Binary Heap, tetapi memiliki aturan perbandingan yang berbeda.

### Analisis 2: Kompleksitas Heap

Operasi insert dan extract pada Binary Heap memiliki kompleksitas waktu O(log n), sedangkan operasi peek memiliki kompleksitas O(1). Heap Sort memiliki kompleksitas waktu O(n log n).

### Analisis 3: Penerapan Priority Queue

Priority Queue dapat digunakan dalam penjadwalan CPU karena tugas dapat diproses berdasarkan tingkat prioritas. Counter digunakan untuk menjaga urutan FIFO ketika beberapa tugas memiliki prioritas yang sama.

## Dokumentasi Hasil Praktikum

### 1. Hasil Program

![Hasil Program](hasil_program.png)

### 2. Hasil Unit Testing

![Hasil Unit Testing](hasil_unittest.png)

## Kesimpulan

Berdasarkan praktikum yang telah dilakukan, Binary Heap dapat digunakan untuk mengelola data secara efisien menggunakan struktur MinHeap dan MaxHeap. Heap Sort dapat mengurutkan data dengan kompleksitas O(n log n). Selain itu, Priority Queue dapat digunakan untuk mengatur urutan pemrosesan tugas berdasarkan prioritas. Seluruh implementasi telah diuji menggunakan unittest dan menghasilkan empat pengujian berhasil.

---

**Praktikum 12 – Struktur Data**  
**Nola Novita Eleujaan**  
**250403010032**
