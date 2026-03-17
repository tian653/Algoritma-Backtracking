# Algortima-Backtracking
## Deskripsi
Project ini merupakan implementasi algoritma **backtracking** untuk menyelesaikan masalah **N-Queens** menggunakan Python. Program menampilkan proses pencarian solusi secara bertahap melalui visualisasi sederhana di terminal/CLI.

## Tujuan
- Memahami konsep algoritma backtracking
- Mengimplementasikan backtracking dalam Python
- Menampilkan langkah-langkah pencarian solusi secara visual

## Pengertian Backtracking
Backtracking adalah teknik pencarian solusi dengan cara mencoba kemungkinan satu per satu. Jika suatu langkah tidak menghasilkan solusi, program akan kembali ke langkah sebelumnya lalu mencoba kemungkinan lain.

## Problem N-Queens
Masalah N-Queens adalah menempatkan N buah queen pada papan catur berukuran N x N sehingga tidak ada dua queen yang saling menyerang pada:
- baris yang sama
- kolom yang sama
- diagonal yang sama

## Cara Kerja Program
1. Program mengisi queen per kolom.
2. Untuk setiap kolom, program mencoba setiap baris.
3. Program memeriksa apakah posisi aman.
4. Jika aman, queen ditempatkan.
5. Program lanjut ke kolom berikutnya.
6. Jika di kolom berikutnya tidak ditemukan solusi, program mundur ke langkah sebelumnya (**backtracking**).
7. Proses diulang sampai solusi ditemukan atau semua kemungkinan habis.

## Simbol Visualisasi
- `Q` = queen
- `.` = kotak kosong
- `x` = posisi yang sedang dicoba

## Cara Menjalankan
Buka terminal di folder project, lalu jalankan:

```bash

FUNCTION solve_n_queens(board, col):
    IF col == N:
        RETURN TRUE

    FOR setiap row dari 0 sampai N-1:
        IF is_safe(board, row, col):
            tempatkan queen di (row, col)

            IF solve_n_queens(board, col + 1) == TRUE:
                RETURN TRUE

            hapus queen di (row, col)   // backtracking

    RETURN FALSE


FUNCTION is_safe(board, row, col):
    CEK baris di sebelah kiri
    CEK diagonal kiri atas
    CEK diagonal kiri bawah

    JIKA tidak ada benturan:
        RETURN TRUE
    ELSE:
        RETURN FALSE
