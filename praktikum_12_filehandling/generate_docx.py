import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

BASE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(BASE, 'assets')
OUT = os.path.join(BASE, 'Practical Module 12 File Handling.docx')

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Inches(0.8)
sec.top_margin = sec.bottom_margin = Inches(0.7)
st = doc.styles['Normal']
st.font.name = 'Times New Roman'
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.font.size = Pt(11)


def para(container, text='', bold=False, italic=False, size=12, align=None, after=6, style=None):
    p = container.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(after)
    if align is not None:
        p.alignment = align
    if text:
        r = p.add_run(text)
        r.bold, r.italic = bold, italic
        r.font.size = Pt(size)
    return p


def img(container, path, width, max_h=None):
    if max_h:
        from PIL import Image
        w, h = Image.open(path).size
        width = min(width, max_h * w / h)
    p = container.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    p.add_run().add_picture(path, width=Inches(width))


C = WD_ALIGN_PARAGRAPH.CENTER

# ---------- Cover ----------
img(doc, os.path.join(A, 'ref', 'logo.png'), 2.2)
para(doc, 'Basic Programming Practicum', bold=True, size=16, align=C)
para(doc, 'INF1053', bold=True, size=14, align=C, after=18)
para(doc, 'Practicum Report 12 : File Handling', bold=True, size=14, align=C, after=18)
para(doc, 'By :', align=C)
para(doc, 'Al-Ghani Desta Setyawan', bold=True, align=C, after=0)
para(doc, 'NIM 2611102441026', bold=True, align=C, after=18)
for t in ['Teknik Informatika', 'Fakultas Sains & Teknologi',
          'Universitas Muhammadiyah Kalimantan Timur', 'Samarinda, 2026']:
    para(doc, t, bold=True, align=C, after=2)
doc.add_page_break()

# ---------- Intro ----------
para(doc, 'Practicum Report 12:', bold=True, size=14, align=C, after=0)
para(doc, 'File Handling', bold=True, size=14, align=C, after=12)
para(doc, 'Main Topic:', bold=True)
para(doc, 'File Handling.', style='List Bullet')
para(doc, 'Learning Objective:', bold=True)
para(doc, 'Implement file handling from C++.', style='List Bullet')
para(doc, 'File Handling:', bold=True, after=8)


def box(title, instructions):
    t = doc.add_table(rows=1, cols=1)
    t.style = 'Table Grid'
    cell = t.rows[0].cells[0]
    cell.paragraphs[0].add_run(title).bold = True
    para(cell, 'Instructions:', after=2)
    for i, s in enumerate(instructions, 1):
        para(cell, f'{i}. {s}', after=2)
    return cell


def result(cell, tid, code_label, extra=None):
    if tid == '12_5':
        para(cell, f'Code ({code_label}):', bold=True, after=2)
        img(cell, os.path.join(A, 'code_12_5a.png'), 5.5, 7.5)
        img(cell, os.path.join(A, 'code_12_5b.png'), 5.5, 7.5)
        para(cell, 'Output:', bold=True, after=2)
        img(cell, os.path.join(A, 'output_12_5.png'), 4.8, 4.0)
    else:
        nt = cell.add_table(rows=1, cols=2)
        nt.autofit = False
        left, right = nt.rows[0].cells
        left.width, right.width = Inches(3.2), Inches(3.3)
        left.paragraphs[0].add_run(f'Code ({code_label}):').bold = True
        img(left, os.path.join(A, f'code_{tid}.png'), 3.0, 4.2)
        right.paragraphs[0].add_run('Output:').bold = True
        img(right, os.path.join(A, f'output_{tid}.png'), 3.1, 2.5)
    for head, body in (extra or []):
        para(cell, head, bold=True, after=2)
        for b in body:
            para(cell, b, after=3)


def heading(n, text):
    if n > 1:
        doc.add_page_break()
    para(doc, f'{n}. {text}', bold=True, after=6)


# ---------- 12.1 ----------
heading(1, 'Reading and Writing File')
c = box('Test 12.1:', [
    'First Program: Create a C++ program that displays your full name and student ID (NIM), then save this information into a file named personal_data.txt.',
    'Second Program: Create a program that opens and reads the contents of the personal_data.txt file, and displays the contents on the screen.',
    'Task: Explain the function of each line of code in both programs.'])
para(c, 'Code, Output, and Explanation 12.1:', bold=True, after=4)
result(c, '12_1', '12_1.cpp', [
    ('Explanation of the code and output:', [
        '#include <iostream>, <fstream>, <string>: Menyertakan library standar untuk I/O konsol, operasi file (ofstream/ifstream), dan tipe data string.',
        'ofstream openFile("personal_data.txt"): Membuat objek output file stream dan membuka/membuat file personal_data.txt untuk ditulisi.',
        'openFile << "Al-Ghani Desta Setyawan\\n" dan openFile << "2611102441026\\n": Menuliskan nama lengkap dan NIM ke dalam file, masing-masing diakhiri baris baru.',
        'openFile.close(): Menutup stream file setelah selesai menulis agar buffer tersimpan sempurna ke disk.',
        'ifstream readFile("personal_data.txt"): Membuat objek input file stream untuk membuka dan membaca file personal_data.txt.',
        'while (getline(readFile, text)): Membaca isi file baris demi baris ke dalam variabel string text hingga akhir file (EOF), lalu cout << text << endl mencetak setiap baris ke layar.',
        'readFile.close(): Menutup stream pembacaan file setelah selesai.'])])

# ---------- 12.2 ----------
heading(2, 'Writing Data to a File')
c = box('Test 12.2:', [
    'First Program: Create a program that writes a list of names into a file named list_of_names.txt using ofstream.',
    'Second Program: Create a program that opens the file list_of_names.txt, reads its contents, and displays them on the screen.',
    'Task: Provide an explanation of each line of code in both programs.'])
para(c, 'Code, Output, and Explanation 12.2:', bold=True, after=4)
result(c, '12_2', '12_2.cpp', [
    ('Explanation of the code and output:', [
        '#include <list>: Menyertakan container std::list untuk menyimpan kumpulan nama bertipe string.',
        'list<string> listOfNames = {"Andy\\n", "Bob\\n", "Charlie\\n"}: Menginisialisasi list berisi tiga nama yang masing-masing sudah memiliki karakter newline.',
        'ofstream openData("list_of_names.txt"): Membuka/membuat file list_of_names.txt untuk mode penulisan (menimpa isi lama jika file sudah ada).',
        'for (string name : listOfNames) openData << name;: Melakukan iterasi pada setiap elemen di listOfNames dan menuliskannya ke file list_of_names.txt.',
        'openData.close(): Menutup file setelah proses penulisan selesai.',
        'ifstream readData("list_of_names.txt"): Membuka file list_of_names.txt untuk dibaca.',
        'while (getline(readData, data)) cout << data << endl;: Membaca tiap baris dari file ke variabel data dan menampilkannya ke layar hingga semua baris selesai dibaca, lalu readData.close() menutup file.'])])

# ---------- 12.3 ----------
heading(3, 'Updating Data in a File')
c = box('Test 12.3:', [
    'First Program: Create a program that adds one new name to the file list_of_names.txt without deleting the existing data, using ios::app mode.',
    'Second Program: Create a program that opens and reads the contents of the file list_of_names.txt after the addition, and display the result.',
    'Task: Provide an explanation of each line of code in both programs.'])
para(c, 'Code, Output, and Explanation 12.3:', bold=True, after=4)
result(c, '12_3', '12_3.cpp', [
    ('Explanation of the code and output:', [
        'ofstream openData("list_of_names.txt", ios::app): Membuka file list_of_names.txt dengan flag ios::app (append mode) agar data baru ditambahkan di akhir file tanpa menghapus isi sebelumnya.',
        'openData << "Daniel\\n": Menambahkan string "Daniel" diikuti newline ke bagian akhir file.',
        'openData.close(): Menutup file setelah penambahan data.',
        'ifstream readData("list_of_names.txt"): Membuka kembali list_of_names.txt untuk membaca isi file terbaru.',
        'while (getline(readData, data)) cout << data << endl;: Membaca dan menampilkan seluruh nama (Andy, Bob, Charlie, Daniel) secara berurutan ke layar, lalu ditutup dengan readData.close().'])])

# ---------- 12.4 ----------
heading(4, 'Deleting Files')
c = box('Test 12.4:', [
    'Create a program to delete the files personal_data.txt and list_of_names.txt.',
    'Ensure the files have been deleted and display a confirmation message on the screen.',
    'Task: Explain each line of code in the file deletion program.'])
para(c, 'Code, Output, and Explanation 12.4:', bold=True, after=4)
result(c, '12_4', '12_4.cpp', [
    ('Explanation of the code and output:', [
        '#include <cstdio>: Menyertakan header standar C yang menyediakan fungsi remove() untuk menghapus file dari sistem berkas.',
        'remove("personal_data.txt") == 0: Fungsi remove() mengembalikan nilai 0 jika file berhasil dihapus, atau nilai non-nol jika gagal (misalnya file tidak ada).',
        'Percabangan if / else mencetak pesan konfirmasi apakah personal_data.txt dan list_of_names.txt berhasil dihapus atau tidak ditemukan.',
        'return 0;: Menandakan program berakhir dengan sukses.'])])

# ---------- 12.5 ----------
heading(5, 'Final Independent Assignment: File Handling Implementation')
c = box('Test 12.5 (Studi Kasus: Sistem Billing Warnet):', [
    'Part 1 (WarnetData): Input nama pelanggan, nomor PC, dan durasi (jam), hitung total biaya (Rp 5.000/jam), simpan ke warnet_billing.txt, dan tampilkan konfirmasi.',
    'Part 2 (ReadWarnetData): Membaca dan menampilkan seluruh isi warnet_billing.txt.',
    'Part 3 (NewWarnetData): Menambahkan data billing baru ke warnet_billing.txt tanpa menghapus data lama (ios::app), lalu membaca dan menampilkan seluruh isinya.',
    'Part 4 (FileManager): Menghapus file warnet_billing.txt dengan konfirmasi (y/n).',
    'Final Note: Menggabungkan seluruh bagian dalam satu program menu terstruktur berbasis OOP.'])
para(c, 'Code and Output 12.5:', bold=True, after=4)
result(c, '12_5', '12_5.cpp', [
    ('Explanation:', [
        'Program mengimplementasikan studi kasus Sistem Billing Warnet dengan konsep OOP, memisahkan setiap tanggung jawab ke dalam empat class: WarnetData, ReadWarnetData, NewWarnetData, dan FileManager.',
        'WarnetData::saveData() membaca input nama pelanggan, nomor PC, dan durasi jam, lalu menghitung total biaya (hours * 5000) dan menyimpannya ke warnet_billing.txt menggunakan ofstream (mode tulis baru).',
        'ReadWarnetData::displayData() membuka warnet_billing.txt dengan ifstream, mengecek file.is_open(), lalu membaca dan menampilkan seluruh catatan billing baris demi baris.',
        'NewWarnetData::addData() membuka warnet_billing.txt dengan flag ios::app agar data pelanggan baru ditambahkan di akhir file tanpa menghapus data sebelumnya, lalu memanggil ReadWarnetData::displayData() untuk menampilkan seluruh catatan terbaru.',
        'FileManager::deleteFile() meminta konfirmasi (y/n) kepada pengguna; jika y/Y, fungsi remove("warnet_billing.txt") dipanggil untuk menghapus file dan menampilkan pesan konfirmasi.',
        'Di dalam main(), perulangan do-while dan switch-case menyajikan menu interaktif (opsi 1-5) untuk menjalankan seluruh fitur secara terstruktur.'])])

# ---------- Conclusion ----------
para(doc, "Explain the Conclusion of Today's Lesson:", bold=True)
for s in [
    'File handling di C++ menggunakan library <fstream> yang menyediakan class ofstream untuk menulis ke file, ifstream untuk membaca dari file, serta fstream untuk keduanya.',
    'Secara default, ofstream membuka file dalam mode overwrite (menimpa isi lama). Untuk menambahkan data di akhir file tanpa menghapus data yang sudah ada, digunakan flag ios::app (append mode).',
    'Selalu pastikan file berhasil dibuka (is_open()) sebelum membaca/menulis, dan tutup stream dengan .close() setelah selesai agar data tersimpan aman ke disk.',
    'Penghapusan file pada sistem berkas dapat dilakukan menggunakan fungsi remove() dari header <cstdio>, yang mengembalikan nilai 0 apabila penghapusan berhasil.',
    'Menggabungkan file handling dengan konsep OOP (membuat class terpisah untuk setiap operasi) membuat kode program menu lebih modular, terstruktur, dan mudah dikelola.']:
    para(doc, s, style='List Bullet', after=3)

doc.save(OUT)
print('Saved:', OUT)
