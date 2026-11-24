/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 12: File Handling - Test 12.3: Updating Data in a File
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
    // First Program: Menambahkan nama baru tanpa menghapus data lama (ios::app)
    ofstream openData("list_of_names.txt", ios::app);
    openData << "Daniel\n";
    openData.close();
    cout << "Nama baru 'Daniel' berhasil ditambahkan ke list_of_names.txt" << endl;

    // Second Program: Membaca kembali isi list_of_names.txt setelah penambahan
    cout << "\nIsi file list_of_names.txt setelah diperbarui:" << endl;
    ifstream readData("list_of_names.txt");
    string data;
    while (getline(readData, data)) {
        cout << data << endl;
    }
    readData.close();

    return 0;
}
