# مشروع نظام إدارة المدرسة (School Management System)

تطبيق بلغة بايثون لإدارة بيانات المدرسة والطلاب والمعلمين والفصول الدراسية باستخدام البرمجة كائنية التوجه (OOP).

## المحتويات (`school pro/school_management12`)
- **`school_management12.py`**: إدارة الطلاب (`Student`) والمعلمين (`Teacher`) والفصول (`Classroom`) والمستويات والتخصصات (`IT`, `IS`, `CYS`, `CS`, `AI`, `GR`) مع دعم حفظ البيانات بصيغة JSON وعرض الجداول باستخدام `tabulate` وواجهة رسومية عبر `PySide6`.
- **`tree.py`**: نافذة عرض شجرية (`MainWindow`) مبنية باستخدام `QTreeWidget` في `PySide6`.

## المتطلبات
لتشغيل المشروع، ثبّت المكتبات التالية:
```bash
pip install PySide6 tabulate
```
