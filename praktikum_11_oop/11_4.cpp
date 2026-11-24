/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 11: Object-Oriented Programming Basics - Test 11.4
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <string>

using namespace std;

class Circle {
public:
    double radius;
    double PI = 3.14;

    Circle(double r) {
        radius = r;
    }

    double area() {
        return PI * radius * radius;
    }

    double circumference() {
        return 2 * PI * radius;
    }
};

int main() {
    Circle bigCircle(7);

    cout << "Circle Area: " << bigCircle.area() << endl;
    cout << "Circle Circumference: " << bigCircle.circumference() << endl;
    return 0;
}
