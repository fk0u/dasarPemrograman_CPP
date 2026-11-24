/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 11: Object-Oriented Programming Basics - Test 11.3
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <string>

using namespace std;

class Rectangle {
public:
    double length;
    double width;

    Rectangle(double l, double w) {
        length = l;
        width = w;
    }

    double area() {
        return length * width;
    }

    double perimeter() {
        return 2 * (length + width);
    }
};

int main() {
    Rectangle r(7, 4);

    cout << "Rectangle Area: " << r.area() << endl;
    cout << "Rectangle Perimeter: " << r.perimeter() << endl;

    return 0;
}
