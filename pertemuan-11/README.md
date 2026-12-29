# PRAKTIKUM 11 – PEMODELAN GRAF DAN ALGORITMA TRAVERSAL

## Identitas Mahasiswa

- Nama: Nola Novita Eleujaan
- NIM: 250403010032
- Mata Kuliah: Struktur Data (B)
- Praktikum: 11

## 1. Tujuan Praktikum

1. Memahami representasi graf menggunakan Adjacency Matrix dan Adjacency List.
2. Mengimplementasikan algoritma BFS dan DFS.
3. Memahami deteksi siklus pada graf.
4. Menemukan jalur terpendek menggunakan BFS.
5. Melakukan pengujian program menggunakan unittest.

## 2. Implementasi Program

Program terdiri dari:

- `custom_queue.py`: Implementasi LinkedQueue.
- `praktikum_11.py`: Implementasi GraphMatrix, GraphList, BFS, DFS, Cycle Detection, dan Shortest Path.
- `test_praktikum_11.py`: Pengujian otomatis program.

## 3. Hasil Pengujian

Program berhasil dijalankan dan menghasilkan:

- Graph Matrix berukuran 5 × 5.
- BFS mengunjungi 6 kota.
- DFS mengunjungi 6 kota.
- Cycle Detection menghasilkan True.
- Shortest Path Malang ke Kediri menghasilkan jalur langsung.

Pengujian unittest berhasil dengan 4 test berstatus OK.

## 4. Analisis

### Analisis 1

Pada graf tidak berarah, matriks adjacency memiliki pola simetris terhadap diagonal utama. Hal ini karena hubungan antara simpul A ke B juga berarti hubungan B ke A. Jika directed=True, hubungan hanya berlaku satu arah sehingga matriks tidak harus simetris.

### Analisis 2

Perintah visited.add(neighbor) harus dilakukan saat simpul dimasukkan ke queue agar simpul yang sama tidak dimasukkan berkali-kali. Jika dilakukan saat dequeue, simpul yang sama dapat masuk antrean lebih dari satu kali dan menyebabkan proses tidak efisien.

### Analisis 3

BFS menjamin jalur terpendek pada graf tanpa bobot karena menelusuri simpul berdasarkan tingkat jarak dari titik awal. DFS tidak menjamin jalur terpendek karena menelusuri satu cabang sampai selesai sebelum mencoba cabang lainnya.

## 5. Kesimpulan

Praktikum 11 berhasil menerapkan representasi graf menggunakan Adjacency Matrix dan Adjacency List, algoritma BFS dan DFS, deteksi siklus, serta pencarian jalur terpendek. Seluruh pengujian unit berhasil dijalankan dengan hasil OK.

## 6. Dokumentasi

Screenshot hasil eksekusi program dan pengujian unittest dilampirkan pada folder dokumentasi praktikum.

![Hasil Program](hasil_program.png)

![Hasil Unit Testing](hasil_unittest.png)
