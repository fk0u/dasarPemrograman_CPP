/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 11: Object-Oriented Programming Basics - Test 11.5
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <string>

using namespace std;

class Employee {
public:
    string name;
    double salary;
    string position;

    Employee(string n, double s, string p) {
        name = n;
        salary = s;
        position = p;
    }

    void increaseSalary() {
        if (position == "Manager") {
            salary += salary * 0.10;
        } else if (position == "Staff") {
            salary += salary * 0.05;
        }
    }

    void info() {
        cout << "Name: " << name << endl;
        cout << "Salary: " << salary << endl;
        cout << "Position: " << position << endl;
    }
};

int main() {
    Employee emp1("Budi", 500000, "Manager");
    emp1.increaseSalary();
    emp1.info();

    return 0;
}
