/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 12: File Handling - Test 12.2: Writing Data to a File
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <fstream>
#include <list>
#include <string>

using namespace std;

int main() {
    // First Program: Menulis daftar nama ke list_of_names.txt
    list<string> listOfNames = {"Andy\n", "Bob\n", "Charlie\n"};
    ofstream openData("list_of_names.txt");
    for (string name : listOfNames) {
        openData << name;
    }
    openData.close();
    cout << "Daftar nama berhasil ditulis ke list_of_names.txt" << endl;

    // Second Program: Membaca dan menampilkan isi list_of_names.txt
    cout << "\nIsi file list_of_names.txt:" << endl;
    ifstream readData("list_of_names.txt");
    string data;
    while (getline(readData, data)) {
        cout << data << endl;
    }
    readData.close();

    return 0;
}
