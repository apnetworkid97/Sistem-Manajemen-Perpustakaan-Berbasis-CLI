# Library Management System

Sistem manajemen perpustakaan sederhana berbasis Python untuk tugas struktur data. Project ini memakai beberapa struktur data manual seperti linked list, queue, dan binary search tree untuk mengelola data buku, peminjaman, favorit, dan rekomendasi.

## Fitur

- Manajemen inventaris buku
- Peminjaman dan pengembalian buku
- Daftar buku favorit
- Daftar rekomendasi buku
- Pencarian buku
- Pengurutan data buku
- Laporan statistik sederhana
- Penyimpanan data ke file JSON
- Seeder CLI untuk generate data contoh

## Struktur Data yang Digunakan

- `SingleLinkedList` untuk data buku dan transaksi
- `DoubleLinkedList` untuk riwayat aktivitas
- `CircularSingleLinkedList` untuk favorit
- `CircularDoubleLinkedList` untuk rekomendasi
- `Queue` untuk antrean peminjaman
- `BinarySearchTree` untuk index pencarian cepat berdasarkan ID

## Struktur Folder

```text
library_management/
|-- algorithms/
|-- core/
|-- data/
|-- data_structures/
|-- menus/
|-- models/
|-- services/
|-- storage/
|-- tests/
|-- main.py
|-- seed.py
`-- README.md
```

## Menjalankan Program

Pastikan Python 3 sudah terpasang, lalu jalankan:

```bash
python main.py
```

## Generate Data Contoh

Untuk membuat data contoh lewat CLI:

```bash
python seed.py
```

Jumlah data bisa diatur:

```bash
python seed.py --books 30 --transactions 10 --favorites 6 --recommendations 6
```

Seeder akan menulis ulang file JSON di folder `data/`.

Untuk menulis ke folder lain:

```bash
python seed.py --data-dir data_demo
```

## Menjalankan Test

Untuk menjalankan seluruh test otomatis:

```bash
python -m unittest discover -s tests -v
```

Test memakai folder data sementara, jadi tidak menimpa isi `data/` milik project.

## File Data

Data disimpan pada folder `data/`:

- `data/books.json`
- `data/transactions.json`
- `data/favorites.json`
- `data/recommendations.json`

Jika file kosong, aplikasi tetap bisa berjalan dengan aman.

## Modul Utama

- `services/inventory_service.py` mengelola data buku
- `services/loan_service.py` mengelola peminjaman dan pengembalian
- `services/favorite_service.py` mengelola favorit
- `services/recommendation_service.py` mengelola rekomendasi
- `services/search_service.py` mengelola pencarian
- `services/sorting_service.py` mengelola pengurutan
- `services/report_service.py` mengelola laporan

## Cakupan Test

- Alur inventory, search, dan sorting
- Alur loan, favorite, recommendation, dan report
- Alur save dan load data
- Kasus error seperti ID duplikat, stok habis, transaksi tidak ditemukan, dan data favorit atau rekomendasi ganda

## Catatan

- Program berjalan lewat interface terminal.
- Data dimuat saat aplikasi dibuka dan disimpan saat aplikasi ditutup.
- Project ini cocok untuk demonstrasi implementasi struktur data dasar pada studi kasus perpustakaan.
