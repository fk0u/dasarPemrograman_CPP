# Praktikum 12: File Handling (C++)

- **Mata Kuliah**: Praktikum Pemrograman Dasar (`INF1053`)
- **Nama**: Al-Ghani Desta Setyawan
- **NIM**: 2611102441026
- **Program Studi**: Teknik Informatika, Fakultas Sains & Teknologi, UMKT

---

## Daftar File Program

| No | File | Topik | Deskripsi Singkat |
|----|------|-------|-------------------|
| 1 | [12_1.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_1.cpp) | Reading & Writing File | Menulis nama & NIM ke `personal_data.txt` lalu membacanya kembali |
| 2 | [12_2.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_2.cpp) | Writing Data to a File | Menulis daftar nama dari `list<string>` ke `list_of_names.txt` lalu membacanya |
| 3 | [12_3.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_3.cpp) | Updating Data in a File | Menambahkan nama baru ke `list_of_names.txt` dengan `ios::app` tanpa menimpa data lama |
| 4 | [12_4.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_4.cpp) | Deleting Files | Menghapus `personal_data.txt` dan `list_of_names.txt` menggunakan `remove()` |
| 5 | [12_5.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_5.cpp) | Final Independent Assignment | Sistem Billing Warnet berbasis OOP & menu (`WarnetData`, `ReadWarnetData`, `NewWarnetData`, `FileManager`) |

---

## Ringkasan & Penjelasan Setiap Program

### 1. Test 12.1 — Reading and Writing File ([12_1.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_1.cpp))
- `ofstream openFile("personal_data.txt");` membuka/membuat file `personal_data.txt` untuk menulis.
- `openFile << ...;` menulis nama lengkap dan NIM ke dalam file.
- `openFile.close();` menutup stream penulisan agar buffer tersimpan.
- `ifstream readFile("personal_data.txt");` membuka file untuk dibaca.
- `while (getline(readFile, text))` membaca isi file baris demi baris dan menampilkannya dengan `cout`.

### 2. Test 12.2 — Writing Data to a File ([12_2.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_2.cpp))
- `list<string> listOfNames = {"Andy\n", "Bob\n", "Charlie\n"};` menyiapkan daftar nama menggunakan container `std::list`.
- `for (string name : listOfNames) openData << name;` menulis seluruh elemen list ke `list_of_names.txt`.
- `ifstream readData("list_of_names.txt");` membuka kembali file dan mencetak setiap baris dengan `getline()`.

### 3. Test 12.3 — Updating Data in a File ([12_3.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_3.cpp))
- `ofstream openData("list_of_names.txt", ios::app);` membuka file dengan mode *append* (`ios::app`) sehingga penulisan baru ditambahkan di akhir file tanpa menghapus data lama.
- `openData << "Daniel\n";` menambahkan nama baru `"Daniel"`.
- `ifstream readData("list_of_names.txt");` menampilkan isi terbaru (`Andy`, `Bob`, `Charlie`, `Daniel`).

### 4. Test 12.4 — Deleting Files ([12_4.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_4.cpp))
- `#include <cstdio>` menyediakan fungsi `remove(const char* filename)`.
- `if (remove("personal_data.txt") == 0)` mengecek apakah penghapusan berhasil (`0` = sukses, non-nol = gagal) dan menampilkan pesan konfirmasi ke layar.

### 5. Test 12.5 — Final Independent Assignment: Sistem Billing Warnet ([12_5.cpp](file:///Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling/12_5.cpp))
Program menerapkan konsep **Object-Oriented Programming (OOP)** untuk studi kasus **Sistem Billing Warnet** dalam satu menu interaktif (`do-while` + `switch-case`):
- **`WarnetData`**: Menginput nama pelanggan, nomor PC, dan durasi (jam), menghitung total biaya (Rp 5.000/jam), lalu menyimpannya ke `warnet_billing.txt` (mode overwrite).
- **`ReadWarnetData`**: Membaca dan menampilkan seluruh isi `warnet_billing.txt`.
- **`NewWarnetData`**: Menambahkan data billing pelanggan baru ke `warnet_billing.txt` menggunakan `ios::app`, lalu memanggil `ReadWarnetData` untuk menampilkan seluruh catatan.
- **`FileManager`**: Meminta konfirmasi `(y/n)` sebelum menghapus `warnet_billing.txt` menggunakan `remove()`.
