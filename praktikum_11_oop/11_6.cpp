/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 11: Object-Oriented Programming Basics - Test 11.6
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <string>

using namespace std;

// ===== 1. Inheritance =====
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

// Subclass ITEmployee mewarisi Employee dan menambah atribut skill
class ITEmployee : public Employee {
public:
    string skill;

    ITEmployee(string n, double s, string p, string sk) : Employee(n, s, p) {
        skill = sk;
    }

    void info() {
        Employee::info();
        cout << "Skill: " << skill << endl;
    }
};

// ===== 2. Polymorphism =====
class Vehicle {
public:
    virtual void move() {
        cout << "Vehicle is moving" << endl;
    }
    virtual ~Vehicle() {}
};

class Car : public Vehicle {
public:
    void move() override {
        cout << "Car drives on the road with four wheels" << endl;
    }
};

class Motorcycle : public Vehicle {
public:
    void move() override {
        cout << "Motorcycle rides on the road with two wheels" << endl;
    }
};

int main() {
    cout << "=== Inheritance ===" << endl;
    ITEmployee it1("Budi", 500000, "Staff", "C++ Programming");
    it1.increaseSalary();
    it1.info();

    cout << endl << "=== Polymorphism ===" << endl;
    Car car;
    Motorcycle motor;
    Vehicle* vehicles[] = {&car, &motor};
    for (Vehicle* v : vehicles) {
        v->move();
    }

    return 0;
}
