/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 12: File Handling - Test 12.4: Deleting Files
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <string>
#include <fstream>
#include <cstdio>

using namespace std;

int main() {
    if (remove("personal_data.txt") == 0) {
        cout << "File personal_data.txt berhasil dihapus." << endl;
    } else {
        cout << "Gagal menghapus personal_data.txt (file tidak ditemukan)." << endl;
    }

    if (remove("list_of_names.txt") == 0) {
        cout << "File list_of_names.txt berhasil dihapus." << endl;
    } else {
        cout << "Gagal menghapus list_of_names.txt (file tidak ditemukan)." << endl;
    }

    return 0;
}
