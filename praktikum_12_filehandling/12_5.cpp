/*
 * Laporan Praktikum Pemrograman Dasar (INF1053)
 * Modul 12: File Handling - Final Independent Assignment (Test 12.5)
 * Studi Kasus: Sistem Billing Warnet (OOP + File Handling)
 * Nama : Al-Ghani Desta Setyawan
 * NIM  : 2611102441026
 * UMKT - Samarinda
 */

#include <iostream>
#include <fstream>
#include <string>
#include <cstdio>

using namespace std;

// Part 1: Saving Warnet Billing Data
class WarnetData {
private:
    string customerName;
    string pcNumber;
    int hours;
    const int ratePerHour = 5000;

public:
    void saveData() {
        cout << "Enter Customer Name: ";
        getline(cin, customerName);
        cout << "Enter PC Number (e.g. PC-01): ";
        getline(cin, pcNumber);
        cout << "Enter Duration (hours): ";
        cin >> hours;
        cin.ignore();

        int totalCost = hours * ratePerHour;

        ofstream file("warnet_billing.txt");
        if (file.is_open()) {
            file << "Customer : " << customerName << "\n";
            file << "PC       : " << pcNumber << "\n";
            file << "Duration : " << hours << " jam\n";
            file << "Total    : Rp " << totalCost << "\n";
            file << "-----------------------------\n";
            file.close();
            cout << "Billing data saved successfully\n";
        } else {
            cout << "Failed to open file.\n";
        }
    }
};

// Part 2: Reading Warnet Billing Data
class ReadWarnetData {
public:
    void displayData() {
        ifstream file("warnet_billing.txt");
        if (file.is_open()) {
            string line;
            cout << "\n--- Warnet Billing Records ---\n";
            while (getline(file, line)) {
                cout << line << endl;
            }
            file.close();
        } else {
            cout << "File warnet_billing.txt not found.\n";
        }
    }
};

// Part 3: Add New Warnet Billing Data
class NewWarnetData {
private:
    string customerName;
    string pcNumber;
    int hours;
    const int ratePerHour = 5000;

public:
    void addData() {
        cout << "Enter Customer Name: ";
        getline(cin, customerName);
        cout << "Enter PC Number (e.g. PC-02): ";
        getline(cin, pcNumber);
        cout << "Enter Duration (hours): ";
        cin >> hours;
        cin.ignore();

        int totalCost = hours * ratePerHour;

        ofstream file("warnet_billing.txt", ios::app);
        if (file.is_open()) {
            file << "Customer : " << customerName << "\n";
            file << "PC       : " << pcNumber << "\n";
            file << "Duration : " << hours << " jam\n";
            file << "Total    : Rp " << totalCost << "\n";
            file << "-----------------------------\n";
            file.close();
            cout << "New billing data added successfully\n";
        } else {
            cout << "Failed to open file.\n";
        }

        ReadWarnetData reader;
        reader.displayData();
    }
};

// Part 4: Deleting File
class FileManager {
public:
    void deleteFile() {
        char confirm;
        cout << "Are you sure you want to delete this file? (y/n): ";
        cin >> confirm;
        cin.ignore();

        if (confirm == 'y' || confirm == 'Y') {
            if (remove("warnet_billing.txt") == 0) {
                cout << "File deleted successfully.\n";
            } else {
                cout << "Failed to delete file (file may not exist).\n";
            }
        } else {
            cout << "File deletion canceled.\n";
        }
    }
};

int main() {
    WarnetData saver;
    ReadWarnetData reader;
    NewWarnetData adder;
    FileManager manager;

    int choice;
    do {
        cout << "\n=== Warnet Billing File System ===\n";
        cout << "1. Save Billing Data\n";
        cout << "2. Read Billing Data\n";
        cout << "3. Add New Billing Data\n";
        cout << "4. Delete Billing File\n";
        cout << "5. Exit\n";
        cout << "Choose menu (1-5): ";
        cin >> choice;
        cin.ignore();

        switch (choice) {
            case 1:
                saver.saveData();
                break;
            case 2:
                reader.displayData();
                break;
            case 3:
                adder.addData();
                break;
            case 4:
                manager.deleteFile();
                break;
            case 5:
                cout << "Exiting program. Thank you!\n";
                break;
            default:
                cout << "Invalid choice. Please try again.\n";
        }
    } while (choice != 5);

    return 0;
}
