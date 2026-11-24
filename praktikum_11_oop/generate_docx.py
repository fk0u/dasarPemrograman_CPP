import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(BASE, 'assets')
OUT = os.path.join(BASE, 'Practical Module 11 Object-Oriented Programming.docx')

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
para(doc, 'Practicum Report 11 : Object-Oriented Programming Basics', bold=True, size=14, align=C, after=18)
para(doc, 'By :', align=C)
para(doc, 'Al-Ghani Desta Setyawan', bold=True, align=C, after=0)
para(doc, 'NIM 2611102441026', bold=True, align=C, after=18)
for t in ['Teknik Informatika', 'Fakultas Sains & Teknologi',
          'Universitas Muhammadiyah Kalimantan Timur', 'Samarinda, 2026']:
    para(doc, t, bold=True, align=C, after=2)
doc.add_page_break()

# ---------- Intro ----------
para(doc, 'Practicum Report 11:', bold=True, size=14, align=C, after=0)
para(doc, 'Object-Oriented Programming Basics', bold=True, size=14, align=C, after=12)
para(doc, 'Main Topic:', bold=True)
para(doc, 'Object-Oriented Programming Basics.', style='List Bullet')
para(doc, 'Learning Objective:', bold=True)
para(doc, 'Implement object-oriented programming basics from C++.', style='List Bullet')
para(doc, 'Object-Oriented Programming Basics:', bold=True, after=8)


def box(title, instructions, example=None, example_w=1.8):
    t = doc.add_table(rows=1, cols=1)
    t.style = 'Table Grid'
    cell = t.rows[0].cells[0]
    cell.paragraphs[0].add_run(title).bold = True
    para(cell, 'Instructions:', after=2)
    for i, s in enumerate(instructions, 1):
        para(cell, f'{i}. {s}', after=2)
    if example:
        para(cell, 'Example:', after=2)
        img(cell, os.path.join(A, 'ref', example), example_w)
    return cell


def result(cell, tid, code_label, extra=None):
    if tid == '11_6':
        para(cell, f'Code ({code_label}):', bold=True, after=2)
        img(cell, os.path.join(A, 'code_11_6a.png'), 5.5, 8.0)
        img(cell, os.path.join(A, 'code_11_6b.png'), 5.5, 7.0)
        para(cell, 'Output:', bold=True, after=2)
        img(cell, os.path.join(A, 'output_11_6.png'), 4.8, 2.2)
    else:
        nt = cell.add_table(rows=1, cols=2)
        nt.autofit = False
        left, right = nt.rows[0].cells
        left.width, right.width = Inches(3.0), Inches(3.5)
        left.paragraphs[0].add_run(f'Code ({code_label}):').bold = True
        img(left, os.path.join(A, f'code_{tid}.png'), 2.7, 3.9)
        right.paragraphs[0].add_run('Output:').bold = True
        img(right, os.path.join(A, f'output_{tid}.png'), 3.4, 2.2)
    for head, body in (extra or []):
        para(cell, head, bold=True, after=2)
        for b in body:
            para(cell, b, after=3)


def heading(n, text):
    if True:
        doc.add_page_break()
    para(doc, f'{n}. {text}', bold=True, after=6)


# ---------- 11.1 ----------
heading(1, 'Class')
c = box('Test 11.1:', [
    'Create a class Students that has the attributes: name, NIM, major',
    "Create a void method named info() that prints the student's information.",
    'Create an object from the class and display the information using the info() method.',
    'Explain the code and its output.',
    'Explain what a constructor is in C++.'])
para(c, 'Code, Output, and Explanation 11.1:', bold=True, after=4)
result(c, '11_1', '11_1.cpp', [
    ('Explanation of the code and output:', [
        'Class Students didefinisikan dengan tiga atribut bertipe string, yaitu name, NIM, dan major, yang '
        'dibuat public agar dapat diakses dari luar class. Method void info() mencetak ketiga atribut tersebut '
        'menggunakan cout. Pada main(), objek s1 dibuat dengan mengisi nilai awal lewat constructor, kemudian '
        's1.info() dipanggil sehingga output menampilkan Name, NIM, dan Major mahasiswa.']),
    ('What is a constructor in C++?', [
        'Constructor adalah method khusus di dalam class yang namanya sama persis dengan nama class, tidak '
        'memiliki tipe kembalian (bahkan void), dan dijalankan otomatis satu kali saat sebuah objek dibuat. '
        'Fungsinya untuk menginisialisasi atribut objek. Pada kode ini, Students(string n, string ni, string m) '
        'memasukkan nilai parameter ke atribut name, NIM, dan major.'])])

# ---------- 11.2 ----------
heading(2, 'Adding a Method in a Class')
c = box('Test 11.2:', [
    'Add a new method called introduction() to the Students class.',
    'Use that method from the Students object that was previously created.'],
    example='example_11_2.png', example_w=2.0)
para(c, 'Code and Output 11.2:', bold=True, after=4)
result(c, '11_2', '11_2.cpp', [
    ('Explanation:', [
        'Method introduction() ditambahkan ke class Students untuk mencetak kalimat perkenalan yang '
        'menggabungkan atribut name, NIM, dan major. Method ini dipanggil dari objek yang sama dengan '
        's1.introduction(), sehingga output info() diikuti kalimat perkenalan.'])])

# ---------- 11.3 ----------
heading(3, 'Creating a Class with a Constructor')
c = box('Test 11.3:', [
    'Create a class named Rectangle that has the attributes length and width.',
    'Create a method named area that calculates the area of the rectangle.',
    'Create a method named perimeter that calculates the perimeter of the rectangle.',
    'Instantiate an object from the class and display its area and perimeter.',
    'Explain the code and its output.'])
para(c, 'Code, Output, and Explanation 11.3:', bold=True, after=4)
result(c, '11_3', '11_3.cpp', [
    ('Explanation:', [
        'Class Rectangle memiliki atribut length dan width (double) yang diisi melalui constructor. Method '
        'area() mengembalikan length * width, sedangkan perimeter() mengembalikan 2 * (length + width). '
        'Objek r dibuat dengan Rectangle r(7, 4), sehingga luasnya 7 x 4 = 28 dan kelilingnya 2 x (7 + 4) = 22.'])])

# ---------- 11.4 ----------
heading(4, 'Creating a Class with Additional Methods')
c = box('Test 11.4:', [
    'Create a class named Circle that has an attribute radius.',
    'Create a method area that calculates the area of a circle (formula: πr²).',
    'Create a method circumference that calculates the circumference of a circle (formula: 2πr).',
    'Add a constructor to initialize the radius attribute.',
    'Instantiate an object and calculate the area and circumference of the circle.'],
    example='example_11_4.png', example_w=1.8)
para(c, 'Code and Output 11.4:', bold=True, after=4)
result(c, '11_4', '11_4.cpp', [
    ('Explanation:', [
        'Class Circle memiliki atribut radius dan konstanta PI = 3.14. Constructor Circle(double r) mengisi '
        'radius. Method area() menghitung PI x r x r = 3.14 x 7 x 7 = 153.86 dan circumference() menghitung '
        '2 x PI x r = 2 x 3.14 x 7 = 43.96 untuk objek bigCircle dengan radius 7.'])])

# ---------- 11.5 ----------
heading(5, 'Modifying a Class with Additional Logic')
c = box('Test 11.5:', [
    'Create a class named Employee that has the attributes name, salary, and position.',
    "Add a method increaseSalary that will calculate the employee's salary increase based on their position: "
    'if the position is "Manager", increase the salary by 10%; if the position is "Staff", increase the salary by 5%.',
    "Add a method info to print the employee's information, including the salary after the increase.",
    'Instantiate an Employee object and call the increaseSalary method.'],
    example='example_11_5.png', example_w=0.9)
para(c, 'Code and Output 11.5:', bold=True, after=4)
result(c, '11_5', '11_5.cpp', [
    ('Explanation:', [
        'Method increaseSalary() memakai percabangan if / else if berdasarkan atribut position. Untuk '
        '"Manager", gaji ditambah 10% (500000 + 50000 = 550000); untuk "Staff", gaji ditambah 5%; posisi lain '
        'tidak berubah. Setelah itu info() mencetak data pegawai dengan gaji yang sudah diperbarui.'])])

# ---------- 11.6 ----------
heading(6, 'Individual Task')
c = box('Test 11.6:', [
    'Inheritance: Modify the Employee class so that it has a subclass named ITEmployee, which includes an '
    'additional skill attribute.',
    'Polymorphism: Create two classes that represent two types of vehicles, for example: Car and Motorcycle. '
    'Both classes must have a method named move() that displays different messages. Create a program that '
    'utilizes polymorphism to call the move() method on each object.'])
para(c, 'Code and Output 11.6:', bold=True, after=4)
result(c, '11_6', '11_6.cpp', [
    ('Explanation:', [
        'Inheritance: ITEmployee diturunkan dari Employee dengan "class ITEmployee : public Employee". '
        'Subclass mewarisi name, salary, position, dan increaseSalary(), lalu menambah atribut skill. '
        'Constructor-nya memanggil constructor Employee lewat initializer list, dan info() di-override untuk '
        'mencetak data Employee ditambah Skill. Gaji Staff 500000 naik 5% menjadi 525000.',
        'Polymorphism: class Vehicle memiliki method virtual move(). Car dan Motorcycle meng-override-nya '
        'dengan pesan yang berbeda. Objek disimpan dalam array pointer Vehicle*, dan pemanggilan v->move() '
        'menjalankan versi method sesuai tipe objek sebenarnya (Car atau Motorcycle) saat runtime.'])])

# ---------- Conclusion ----------
para(doc, "Explain the Conclusion of Today's Lesson:", bold=True)
for s in [
    'Class adalah cetak biru yang mengelompokkan atribut (data) dan method (perilaku) dalam satu kesatuan, '
    'sedangkan objek adalah hasil instansiasi dari class tersebut.',
    'Constructor menginisialisasi atribut objek secara otomatis saat objek dibuat, sehingga kode lebih ringkas '
    'dan objek selalu berada dalam keadaan awal yang valid.',
    'Method di dalam class dapat memuat logika seperti perhitungan (luas, keliling) dan percabangan '
    '(kenaikan gaji berdasarkan posisi), sehingga data dan prosesnya tetap menyatu.',
    'Inheritance memungkinkan class baru memakai ulang atribut dan method class induk serta menambah '
    'fitur sendiri, sedangkan polymorphism memungkinkan method bernama sama (move()) berperilaku berbeda '
    'tergantung tipe objeknya.']:
    para(doc, s, style='List Bullet', after=3)

doc.save(OUT)
print('saved', OUT)
