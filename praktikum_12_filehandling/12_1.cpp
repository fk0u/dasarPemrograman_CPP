/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 12: File Handling - Test 12.1: Reading and Writing File
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
    // First Program: Menulis nama lengkap dan NIM ke personal_data.txt
    ofstream openFile("personal_data.txt");
    openFile << "Al-Ghani Desta Setyawan\n";
    openFile << "2611102441026\n";
    openFile.close();
    cout << "Data berhasil disimpan ke personal_data.txt" << endl;

    // Second Program: Membaca dan menampilkan isi personal_data.txt
    cout << "\nIsi file personal_data.txt:" << endl;
    ifstream readFile("personal_data.txt");
    string text;
    while (getline(readFile, text)) {
        cout << text << endl;
    }
    readFile.close();

    return 0;
}
