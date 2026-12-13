# مشروع نظام إدارة المدرسة (School Management System)

نظام متكامل لإدارة بيانات المدرسة مبني بلغة **Python** وفق مبادئ **البرمجة كائنية التوجه (OOP)**. يتيح النظام إدارة الطلاب والمعلمين والفصول الدراسية والدرجات، مع التحقق من صحة المدخلات، وحفظ البيانات واسترجاعها بصيغة **JSON**، وعرض البيانات إما في الطرفية باستخدام `tabulate` أو عبر واجهة رسومية شجرية باستخدام **PySide6**.

---

## المميزات الرئيسية
- **إدارة الكيانات الدراسية:** إضافة، تعديل، حذف، وبحث للطلاب (`Student`) والمعلمين (`Teacher`) والفصول (`Classroom`).
- **التخصصات والمستويات:** يدعم المستويات الدراسية `1` إلى `4` والتخصصات: `IT`, `IS`, `CYS`, `CS`, `AI`, `GR`.
- **التحقق من المدخلات (Validation):**
  - المعرف (`ID`): عدد صحيح موجب أكبر من 0.
  - رقم الهاتف: 9 أرقام تبدأ بـ `77` أو `78`.
  - البريد الإلكتروني: صيغة بريد صحيحة وعدم تكرار البريد.
  - الاسم: حروف ومسافات فقط.
- **حفظ البيانات تلقائياً:** تخزين واسترجاع البيانات من ملف `school_data.json`.
- **طريقتان للعرض:**
  1. جداول منظمة في الطرفية عبر مكتبة `tabulate`.
  2. واجهة رسومية تفاعلية (`QTreeWidget`) عبر مكتبة `PySide6`.

---

## هيكلة المشروع

```text
.
├── .gitignore
├── README.md
└── school pro/
    └── school_management12/
        ├── school_management12.py   # المنطق الأساسي، الكلاسات، القائمة التفاعلية، وحفظ JSON
        └── tree.py                  # الواجهة الرسومية الشجرية (MainWindow) باستخدام PySide6
```

---

## مخطط الفئات (Class Diagram)

```mermaid
classDiagram
    class Person {
        +int id
        +str name
        +str phone_number
        +str email
    }

    class Student {
        +str specialization
        +int level
        +dict grades
    }

    class Teacher {
    }

    class Classroom {
        +int id
        +int teacher_id
        +list students
    }

    class School {
        +bool graphic
        +list students
        +list teachers
        +list classrooms
        +list levels
        +list specializations
        +dict subject_counts
        +gui(table, headers)
        +add_student(student)
        +add_teacher(teacher)
        +add_classroom(classroom)
        +remove_student(student_id, specialization, level)
        +remove_teacher(teacher_id)
        +remove_classroom(classroom_id)
        +update_student(...)
        +update_teacher(...)
        +update_classroom(...)
        +display_students(...)
        +display_teachers()
        +display_classrooms()
        +search_student(...)
        +search_teacher(...)
        +search_classroom(...)
        +save_to_file(filename)
        +load_from_file(filename)
    }

    class MainWindow {
        +QTreeWidget tree_widget
        +on_item_clicked(item, column)
    }

    Person <|-- Student : يرث من
    Person <|-- Teacher : يرث من
    School "1" o-- "*" Student : يدير
    School "1" o-- "*" Teacher : يدير
    School "1" o-- "*" Classroom : يدير
    Classroom "*" --> "1" Teacher : teacher_id
    Classroom "*" o-- "*" Student : students
    School ..> MainWindow : يعرض البيانات عبر
```

---

## مخطط تدفق العمل (System Flowchart)

```mermaid
flowchart TD
    A["تشغيل البرنامج main()"] --> B["تحميل البيانات من school_data.json"]
    B --> C{"القائمة الرئيسية"}
    C -->|"1. Add Data"| D["إضافة طالب / معلم / فصل"]
    C -->|"2. Remove/Update Data"| E["حذف أو تعديل طالب / معلم / فصل"]
    C -->|"3. Display Data"| F["عرض البيانات (طالب / معلم / فصل)"]
    C -->|"4. Save and Exit"| G["حفظ البيانات في school_data.json والخروج"]

    D --> H["التحقق من المدخلات (ID, Phone, Email)"]
    H --> C
    E --> C
    F --> I{"طريقة العرض"}
    I -->|"CLI"| J["طباعة جدول عبر tabulate"]
    I -->|"GUI"| K["فتح نافذة MainWindow عبر PySide6"]
    J --> C
    K --> C
```

---

## المتطلبات وطريقة التشغيل

1. **تثبيت المكتبات المطلوبة:**
   ```bash
   pip install PySide6 tabulate
   ```

2. **تشغيل النظام:**
   ```bash
   cd "school pro/school_management12"
   python school_management12.py
   ```
