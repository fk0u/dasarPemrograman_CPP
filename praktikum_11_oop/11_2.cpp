/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 11: Object-Oriented Programming Basics - Test 11.2
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <string>

using namespace std;

class Students {
public:
    string name;
    string NIM;
    string major;

    Students(string n, string ni, string m) {
        name = n;
        NIM = ni;
        major = m;
    }

    void info() {
        cout << "Name: " << name << endl;
        cout << "NIM: " << NIM << endl;
        cout << "Major: " << major << endl;
    }

    // Method baru
    void introduction() {
        cout << "Hello, my name is " << name << ", my NIM is " << NIM
             << ", and I study " << major << "." << endl;
    }
};

int main() {
    Students s1("Al-Ghani Desta Setyawan", "2611102441026", "Teknik Informatika");

    s1.info();
    s1.introduction();
    return 0;
}
