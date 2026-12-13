
import json
import re
import os
from tabulate import tabulate
from tree import MainWindow
from PySide6.QtWidgets import QApplication



class Person:
    
    def __init__(self, id, name, phone_number, email):
        self.id = id
        self.name = name
        self.phone_number = phone_number
        self.email = email

class Student(Person):
    def __init__(self, id, name, phone_number, email, specialization, level, grades=None):
        super().__init__(id, name, phone_number, email)
        self.specialization = specialization
        self.level = level
        self.grades = grades or {}

class Teacher(Person):
    def __init__(self, id, name, phone_number, email):
        super().__init__(id, name, phone_number, email)

class Classroom:
    def __init__(self, id, teacher_id,students):
        self.id = id
        self.teacher_id = teacher_id
        self.students = students

class School:
    graphic=True
    def __init__(self):
        self.students = []
        self.teachers = []
        self.classrooms = []
        self.levels = [1, 2, 3, 4]
        self.specializations = ['IT', 'IS', 'CYS', 'CS', 'AI', 'GR']
        self.subject_counts = {1: 7, 2: 6, 3: 7, 4: 5}  # Subject counts for each level

    def gui(self,table,headers):
        app = QApplication.instance() 
        if not app: 
            app = QApplication([])
        window = MainWindow(table,headers)
        window.show()
        app.exec()


    # def add_student(self, student): #الاصليه
    #     if any(s.id == student.id for s in self.students):
    #         raise ValueError("Student ID already exists.")
    #     if any(s.phone_number == student.phone_number for s in self.students):
    #         raise ValueError("Phone number already exists.")
    #     if any(s.email == student.email for s in self.students):
    #         raise ValueError("Email already exists.")
    #     self.students.append(student)

    def add_student(self, student):
        # التحقق من تكرار معرف الطالب داخل نفس التخصص والمستوى
        # if any(s.id == student.id and s.specialization == student.specialization and s.level == student.level for s in self.students):
        #     raise ValueError("Student ID already exists in this specialization.")

        if any(s.id == student.id for s in self.students):
            raise ValueError("Student ID already exists in this specialization.")
        
        # التحقق من تكرار رقم الهاتف والبريد الإلكتروني على مستوى الكل
        if any(s.phone_number == student.phone_number for s in self.students):
            raise ValueError("Phone number already exists.")
        if any(s.email == student.email for s in self.students):
            raise ValueError("Email already exists.")
        
        # إضافة الطالب إلى القائمة
        self.students.append(student)


    def add_teacher(self, teacher):
        if any(t.id == teacher.id for t in self.teachers):
            raise ValueError("Teacher ID already exists.")
        if any(t.phone_number == teacher.phone_number for t in self.teachers):
            raise ValueError("Phone number already exists.")
        if any(t.email == teacher.email for t in self.teachers):
            raise ValueError("Email already exists.")
        self.teachers.append(teacher)

    def add_classroom(self, classroom):
        if any(c.id == classroom.id for c in self.classrooms):
            raise ValueError("Classroom ID already exists.")
        self.classrooms.append(classroom)

    


    # def remove_student(self, student_id):
    #     self.students = [student for student in self.students if student.id != student_id]
    def remove_student(self, student_id, specialization, level):
        # تصفية الطلاب بناءً على التخصص والمستوى والمعرف
        matching_students = [student for student in self.students if student.id == student_id and student.specialization.upper() == specialization and student.level == level]
        
        if matching_students:
            self.students = [student for student in self.students if not (student.id == student_id and student.specialization.upper() == specialization and student.level == level)]
            print("Student removed successfully.")
        else:
            print("Error: No student found with the given ID, specialization, and level.")


    def remove_teacher(self, teacher_id):
        self.teachers = [teacher for teacher in self.teachers if teacher.id != teacher_id]

    def remove_classroom(self, classroom_id):
        self.classrooms = [classroom for classroom in self.classrooms if classroom.id != classroom_id]

    def update_student(self, student_id, name=None, phone_number=None, email=None, specialization=None, level=None):
        for student in self.students:
            if student.id == student_id:
                if name:
                    student.name = name
                if phone_number:
                    validate_phone(phone_number)
                    if any(s.phone_number == phone_number for s in self.students if s.id != student_id):
                        raise ValueError("Phone number already exists.")
                    student.phone_number = phone_number
                if email:
                    validate_email(email, [s.email for s in self.students if s.id != student_id])
                    student.email = email
                if specialization and specialization in self.specializations:
                    student.specialization = specialization
                if level and level in self.levels:
                    student.level = level
                return
        raise ValueError("Student not found.")

    def update_teacher(self, teacher_id, name=None, phone_number=None, email=None):
        for teacher in self.teachers:
            if teacher.id == teacher_id:
                if name:
                    teacher.name = name
                if phone_number:
                    validate_phone(phone_number)
                    if any(t.phone_number == phone_number for t in self.teachers if t.id != teacher_id):
                        raise ValueError("Phone number already exists.")
                    teacher.phone_number = phone_number
                if email:
                    validate_email(email, [t.email for t in self.teachers if t.id != teacher_id])
                    teacher.email = email
                return
        raise ValueError("Teacher not found.")

    def update_classroom(self, classroom_id, teacher_id=None):
        for classroom in self.classrooms:
            if classroom.id == classroom_id:
                if teacher_id:
                    classroom.teacher_id = teacher_id
                return
        raise ValueError("Classroom not found.")

    def save_to_file(self, filename):
        data = {
            'students': [s.__dict__ for s in self.students],
            'teachers': [t.__dict__ for t in self.teachers],
            'classrooms': [c.__dict__ for c in self.classrooms],
        }
        with open(filename, 'w') as file:
            json.dump(data, file)

    # def load_from_file(self, filename): 
    #     with open(filename, 'r') as file:
    #         data = json.load(file)
            
    #     self.students = [Student(**s) for s in data['students']]
    #     self.teachers = [Teacher(**t) for t in data['teachers']]
    #     self.classrooms = [Classroom(**c) for c in data['classrooms']] الاصليه

    

    def load_from_file(self, filename): # المعدله
        try:
            # التحقق من وجود الملف
            if os.path.exists(filename):
                with open(filename, 'r') as file:
                    # التحقق من أن الملف غير فارغ
                    if os.stat(filename).st_size == 0:
                        print(f"Error: {filename} is empty.")
                        return
                    data = json.load(file)
            else:
                print(f"Error: {filename} does not exist.")
                return

            # تحميل البيانات
            self.students = [Student(**s) for s in data['students']]
            self.teachers = [Teacher(**t) for t in data['teachers']]
            self.classrooms = [Classroom(**c) for c in data['classrooms']]

        # إذا كان هناك خطأ في قراءة JSON
        except json.JSONDecodeError:
            print(f"Error: {filename} contains invalid JSON data.")
        # إذا حدث خطأ عام آخر
        except Exception as e:
            print(f"An error occurred: {e}")


    # def display_students(self, specialization=None, level=None):  # الصليه
    #     students = self.students
    #     if specialization:
    #         students = [s for s in students if s.specialization == specialization]
    #     if level:
    #         students = [s for s in students if s.level == level]

    #     if students:
    #         table = []
    #         for s in students:
    #             if s.level:
    #                 num_subjects = self.subject_counts.get(s.level, 0)
    #                 total_grades = sum(s.grades.get(f"Subject{i+1}", 0) for i in range(num_subjects))
    #                 percentage = (total_grades / (num_subjects * 100)) * 100
    #                 row = [str(s.id), s.name, s.phone_number, s.email, s.specialization, str(s.level), str(total_grades), f"{percentage:.2f}%"]
    #             else:
    #                 row = [str(s.id), s.name, s.phone_number, s.email, s.specialization, str(s.level)]

    #             table.append(row)
    #         headers = ["ID", "Name", "Phone", "Email", "Specialization", "Level"]
    #         if s.level:
    #             headers.extend(["Total Grades", "Percentage"])
    #         print(tabulate(table, headers=headers, tablefmt="grid"))
    #     else:
    #         print("No students found.")

    #     if self.graphic:
    #         self.gui(table,headers)


    def display_students(self, specialization=None, level=None): # المعدله
        # تصفية الطلاب بناءً على التخصص والمستوى إذا تم توفيرهم
        students = self.students
        if specialization:
            students = [s for s in students if s.specialization.lower() == specialization.lower()]
        if level:
            students = [s for s in students if str(s.level) == str(level)]

        # التحقق مما إذا كان هناك طلاب متاحين بعد التصفية
        if students:
            table = []
            for s in students:
                if s.level:
                    # التحقق من عدد المواد للمستوى الحالي
                    num_subjects = self.subject_counts.get(s.level, 0)
                    # حساب إجمالي الدرجات والنسبة المئوية
                    total_grades = sum(s.grades.get(f"Subject{i+1}", 0) for i in range(num_subjects))
                    # منع تقسيم على الصفر في حالة عدم وجود درجات
                    percentage = (total_grades / (num_subjects * 100) * 100) if num_subjects > 0 else 0
                    # إنشاء الصف للطالب
                    row = [str(s.id), s.name, s.phone_number, s.email, s.specialization, str(s.level), 
                        str(total_grades), f"{percentage:.2f}%"]
                else:
                    row = [str(s.id), s.name, s.phone_number, s.email, s.specialization, str(s.level)]

                table.append(row)

            # إعداد رؤوس الجدول
            headers = ["ID", "Name", "Phone", "Email", "Specialization", "Level"]
            if students[0].level:
                headers.extend(["Total Grades", "Percentage"])

            # عرض الجدول باستخدام tabulate
            print(tabulate(table, headers=headers, tablefmt="grid"))
        else:
            print("No students found.")
            # لضمان أن الجدول والرؤوس موجودة حتى لو لم يكن هناك بيانات
            table = []
            headers = ["No Data Available"]

        # استدعاء واجهة المستخدم الرسومية إذا كانت متاحة
        if self.graphic:
            self.gui(table, headers)
        

    def display_teachers(self):
        if self.teachers:
            table = [[str(t.id), t.name, t.phone_number, t.email] for t in self.teachers]
            headers=["ID", "Name", "Phone", "Email"]
            print(tabulate(table, headers=headers, tablefmt="grid"))
            if self.graphic:
               self.gui(table,headers)
        else:
            print("No teachers found.")
        

    def display_classrooms(self):
        if self.classrooms:
            table = [[str(c.id), str(c.teacher_id),str( len(c.students))] for c in self.classrooms]
            headers=["ID", "Teacher ID", "Number of Students"]
            print(tabulate(table, headers=headers, tablefmt="grid"))
            if self.graphic:
               self.gui(table,headers)
        else:
            print("No classrooms found.")
        

    def search_student(self, specialization, level, search_by, search_value):
    # تحقق من صحة معيار البحث
        if search_by not in ['id', 'name']:
            raise ValueError("Invalid search criteria. Use 'id' or 'name'.")

        # تصفية الطلاب بناءً على التخصص والمستوى
        students = [s for s in self.students if s.specialization.lower() == specialization.lower() and str(s.level) == str(level)]
        
        # البحث حسب المعرف (id)
        if search_by == 'id':
            try:
                # تحويل قيمة البحث إلى int
                search_value = int(search_value)
            except ValueError:
                print("Invalid ID format. Please enter a numeric ID.")
                return
            
            # البحث عن الطالب بناءً على المعرف
            student = next((s for s in students if s.id == search_value), None)
        # البحث حسب الاسم
        elif search_by == 'name':
            student = next((s for s in students if s.name.lower() == search_value.lower()), None)

        # عرض النتائج
        if student:
            num_subjects = self.subject_counts.get(student.level, 0)
            total_grades = sum(student.grades.get(f"Subject{i+1}", 0) for i in range(num_subjects))
            percentage = (total_grades / (num_subjects * 100)) * 100
            table = [[student.id, student.name, student.phone_number, student.email, student.specialization, student.level, total_grades, f"{percentage:.2f}%"]]
            headers = ["ID", "Name", "Phone", "Email", "Specialization", "Level", "Total Grades", "Percentage"]
            print(tabulate(table, headers=headers, tablefmt="grid"))
        else:
            print("Student not found.")


    def search_teacher(self, search_by, search_value):
        if search_by not in ['id', 'name']:
            raise ValueError("Invalid search criteria. Use 'id' or 'name'.")

        # البحث باستخدام المعرف (ID)
        if search_by == 'id':
            # التحقق من أن المعرف المدخل هو رقم
            if not search_value.isdigit():
                print("Invalid ID. Please enter a numeric value.")
                return

            teacher = next((t for t in self.teachers if str(t.id) == str(search_value)), None)
            if teacher:
                table = [[teacher.id, teacher.name, teacher.phone_number, teacher.email]]
                headers = ["ID", "Name", "Phone", "Email"]
                print(tabulate(table, headers=headers, tablefmt="grid"))
            else:
                print("Teacher not found.")

        # البحث باستخدام الاسم
        elif search_by == 'name':
            matching_teachers = [t for t in self.teachers if t.name.lower() == search_value.lower()]
            if matching_teachers:
                table = [[t.id, t.name, t.phone_number, t.email] for t in matching_teachers]
                headers = ["ID", "Name", "Phone", "Email"]
                print(tabulate(table, headers=headers, tablefmt="grid"))
            else:
                print("No teachers found with the given name.")


    def search_classroom(self, search_by, search_value):
        if search_by not in ['id', 'teacher_id']:
            raise ValueError("Invalid search criteria. Use 'id' or 'teacher_id'.")
        
        if search_by == 'id':
            classroom = next((c for c in self.classrooms if c.id == search_value), None)
            if classroom:
                table = [[classroom.id, classroom.teacher_id, len(classroom.students)]]
                headers = ["ID", "Teacher ID", "Number of Students"]
                print(tabulate(table, headers=headers, tablefmt="grid"))
            else:
                print("Classroom not found.")
        
        elif search_by == 'teacher_id':
            matching_classrooms = [c for c in self.classrooms if c.teacher_id == search_value]
            if matching_classrooms:
                table = [[c.id, c.teacher_id, len(c.students)] for c in matching_classrooms]
                headers = ["ID", "Teacher ID", "Number of Students"]
                print(tabulate(table, headers=headers, tablefmt="grid"))
            else:
                print("No classrooms found with the given teacher ID.")

def validate_id(value):
    try:
        id = int(value)
        if id <= 0:
            raise ValueError("ID must be greater than 0.")
        return id
    except ValueError:
        raise ValueError("ID must be an integer greater than 0.")

def validate_phone(phone_number):
    if not re.match(r'^(77|78)\d{7}$', phone_number):
        raise ValueError("Phone number must be a 10-digit number.")

def validate_email(email, existing_emails):
    if not re.match(r'^\S+@\S+\.\w+$', email):
        raise ValueError("Invalid email format.")
    if email in existing_emails:
        raise ValueError("Email already exists.")

def main():
    school = School()
    filename = 'school_data.json'
    
    try:
        school.load_from_file(filename)
    except FileNotFoundError:
        print("No previous data found. Starting fresh.")

    while True:
        print("\n\n====School Management System==== \n1. Add Data")
        print("2. Remove/Update Data")
        print("3. Display Data")
        print("4. Save and Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            print("\n1. Add Student")
            print("2. Add Teacher")
            print("3. Add Classroom")
            sub_choice = input("Enter your choice: ")

            if sub_choice == '1':
                id_str = input("Enter Student ID: ")
                try:
                    id = validate_id(id_str)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                name = input("Enter Name: ").strip().title()

                # التحقق من أن الاسم يحتوي فقط على حروف
                if not name.replace(" ", "").isalpha():  # السماح بالمسافات بين الكلمات
                    print("Error: Name should only contain letters.")
                    continue

                phone_number = input("Enter Phone Number: ")
                email = input("Enter Email: ")

                try:
                    validate_phone(phone_number)
                    validate_email(email, [s.email for s in school.students])
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                specialization = input("Enter Specialization: [ IT, IS, CYS, CS, AI, GR ]: ").upper()
                if specialization not in ['IT', 'IS', 'CYS', 'CS', 'AI', 'GR']:
                    print("Error: Invalid specialization. Please enter one of the following: IT, IS, CYS, CS, AI, GR.")
                    continue
                level_str = input("Enter Level (1, 2, 3, 4): ")
                try:
                    level = int(level_str)
                    if level not in [1, 2, 3, 4]:
                        print("Error: Invalid level. Please enter a number between 1 and 4.")
                        continue
                except ValueError:
                    print("Error: Level must be a number between 1 and 4.")
                    continue
            
                
                try:
                    level = int(level_str)
                    if level not in school.levels:
                        raise ValueError("Invalid level.")
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                grades = {}
                num_subjects = school.subject_counts.get(level, 0)
                for i in range(num_subjects):
                    subject = f"Subject{i+1}"
                    grade_str = input(f"Enter grade for {subject} (0-100): ")
                    try:
                        grade = int(grade_str)
                        if grade < 0 or grade > 100:
                            raise ValueError("Grade must be between 0 and 100.")
                        grades[subject] = grade
                    except ValueError as e:
                        print(f"Error: {e}")
                        break
                else:
                    student = Student(id, name, phone_number, email, specialization, level, grades)
                    try:
                        school.add_student(student)
                        print("Student added successfully.")
                    except ValueError as e:
                        print(f"Error: {e}")

            elif sub_choice == '2':
                id_str = input("Enter Teacher ID: ")
                try:
                    id = validate_id(id_str)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                name = input("Enter Name: ").strip().title()
                
                # التحقق من أن الاسم يحتوي فقط على حروف
                if not name.replace(" ", "").isalpha():  # السماح بالمسافات بين الكلمات
                    print("Error: Name should only contain letters.")
                    continue
                
                phone_number = input("Enter Phone Number: ")
                email = input("Enter Email: ")

                try:
                    validate_phone(phone_number)
                    validate_email(email, [t.email for t in school.teachers])
                except ValueError as e:
                    print(f"Error: {e}")
                    continue

                teacher = Teacher(id, name, phone_number, email)
                try:
                    school.add_teacher(teacher)
                    print("Teacher added successfully.")
                except ValueError as e:
                    print(f"Error: {e}")


            elif sub_choice == '3':
                id_str = input("Enter Classroom ID: ")
                try:
                    id = validate_id(id_str)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                teacher_id_str = input("Enter Teacher ID for this classroom: ")
                try:
                    teacher_id = validate_id(teacher_id_str)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                classroom = Classroom(id, teacher_id)
                try:
                    school.add_classroom(classroom)
                    print("Classroom added successfully.")
                except ValueError as e:
                    print(f"Error: {e}")

        elif choice == '2':
            print("\n1. Remove Student")
            print("2. Remove Teacher")
            print("3. Remove Classroom")
            print("4. Update Student")
            print("5. Update Teacher")
            print("6. Update Classroom")
            sub_choice = input("Enter your choice: ")

            if sub_choice == '1':
                specialization = input("Enter Specialization (IT, IS, CYS, CS, AI, GR): ").upper()
                if specialization not in ['IT', 'IS', 'CYS', 'CS', 'AI', 'GR']:
                    print("Error: Invalid specialization. Please enter one of the following: IT, IS, CYS, CS, AI, GR.")
                    continue
                
                level_str = input("Enter Level (1, 2, 3, 4): ")
                try:
                    level = int(level_str)
                    if level not in [1, 2, 3, 4]:
                        print("Error: Invalid level. Please enter a number between 1 and 4.")
                        continue
                except ValueError:
                    print("Error: Level must be a number between 1 and 4.")
                    continue

                id_str = input("Enter Student ID to remove: ")
                try:
                    id = validate_id(id_str)
                    school.remove_student(id, specialization, level)
                    print("Student removed successfully.")
                except ValueError as e:
                    print(f"Error: {e}")


            elif sub_choice == '2':
                id_str = input("Enter Teacher ID to remove: ")
                try:
                    id = validate_id(id_str)
                    school.remove_teacher(id)
                    print("Teacher removed successfully.")
                except ValueError as e:
                    print(f"Error: {e}")

            elif sub_choice == '3':
                id_str = input("Enter Classroom ID to remove: ")
                try:
                    id = validate_id(id_str)
                    school.remove_classroom(id)
                    print("Classroom removed successfully.")
                except ValueError as e:
                    print(f"Error: {e}")

            elif sub_choice == '4':
                id_str = input("Enter Student ID to update: ")
                try:
                    id = validate_id(id_str)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                name = input("Enter new Name (leave blank if unchanged): ").strip().title()

                # التحقق من أن الاسم يحتوي فقط على حروف
                if not name.replace(" ", "").isalpha():  # السماح بالمسافات بين الكلمات
                    print("Error: Name should only contain letters.")
                    continue

                phone_number = input("Enter new Phone Number (leave blank if unchanged): ")
                email = input("Enter new Email (leave blank if unchanged): ")
                specialization = input("Enter new Specialization (leave blank if unchanged): [ IT, IS, CYS, CS, AI, GR] :  ").upper()
                if specialization not in ['IT', 'IS', 'CYS', 'CS', 'AI', 'GR']:
                    print("Error: Invalid specialization. Please enter one of the following: IT, IS, CYS, CS, AI, GR.")
                    continue
                level_str = input("Enter new Level (leave blank if unchanged): [1, 2, 3, 4] ")
                
                try:
                    level = int(level_str) if level_str else None
                    if level and level not in school.levels:
                        raise ValueError("Invalid level.")
                    if phone_number:
                        validate_phone(phone_number)
                    if email:
                        validate_email(email, [s.email for s in school.students if s.id != id])
                    school.update_student(id, name, phone_number, email, specialization, level)
                    print("Student updated successfully.")
                except ValueError as e:
                    print(f"Error: {e}")

            elif sub_choice == '5':
                id_str = input("Enter Teacher ID to update: ")
                try:
                    id = validate_id(id_str)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                name = input("Enter new Name (leave blank if unchanged): ").strip().title()

                # التحقق من أن الاسم يحتوي فقط على حروف
                if not name.replace(" ", "").isalpha():  # السماح بالمسافات بين الكلمات
                    print("Error: Name should only contain letters.")
                    continue

                phone_number = input("Enter new Phone Number (leave blank if unchanged): ")
                email = input("Enter new Email (leave blank if unchanged): ")
                
                try:
                    if phone_number:
                        validate_phone(phone_number)
                    if email:
                        validate_email(email, [t.email for t in school.teachers if t.id != id])
                    school.update_teacher(id, name, phone_number, email)
                    print("Teacher updated successfully.")
                except ValueError as e:
                    print(f"Error: {e}")

            elif sub_choice == '6':
                id_str = input("Enter Classroom ID to update: ")
                try:
                    id = validate_id(id_str)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                teacher_id_str = input("Enter new Teacher ID (leave blank if unchanged): ")
                try:
                    teacher_id = validate_id(teacher_id_str) if teacher_id_str else None
                    school.update_classroom(id, teacher_id)
                    print("Classroom updated successfully.")
                except ValueError as e:
                    print(f"Error: {e}")

        elif choice == '3':
            print("\n1. Display Students")
            print("2. Display Teachers")
            print("3. Display Classrooms")
            print("4. Search Student")
            print("5. Search Teacher")
            print("6. Search Classroom")
            sub_choice = input("Enter your choice: ")

            if sub_choice == '1':
                specialization = input("Enter Specialization (leave blank for all):[ IT, IS, CYS, CS, AI, GR] : ").upper() or None
                if specialization not in ['IT', 'IS', 'CYS', 'CS', 'AI', 'GR']:
                    print("Error: Invalid specialization. Please enter one of the following: IT, IS, CYS, CS, AI, GR.")
                    continue
                level_str = input("Enter Level (leave blank for all):[1, 2, 3, 4] :  ")
                try:
                    level = int(level_str) if level_str else None
                    school.display_students(specialization, level)
                except ValueError as e:
                    print(f"Error: {e}")

            elif sub_choice == '2':
                school.display_teachers()

            elif sub_choice == '3':
                school.display_classrooms()

            elif sub_choice == '4':
                specialization = input("Enter Specialization:[ IT, IS, CYS, CS, AI, GR ] : ").upper()
                level_str = input("Enter Level:[1, 2, 3, 4] :  ")
                try:
                    level = int(level_str)
                    search_by = input("Search by ID or name? ").lower()
                    search_value = input(f"Enter {search_by.capitalize()}: ")
                    school.search_student(specialization, level, search_by, search_value)
                except ValueError as e:
                    print(f"Error: {e}")

            elif sub_choice == '5':
                search_by = input("Search by ID or name? ").lower()
                search_value = input(f"Enter {search_by.capitalize()}: ")
                school.search_teacher(search_by, search_value)

            elif sub_choice == '6':
                search_by = input("Search by ID or teacher ID? ").lower()
                search_value = input(f"Enter {search_by.capitalize()}: ")
                school.search_classroom(search_by, search_value)

        elif choice == '4':
            school.save_to_file(filename)
            print("Data saved successfully.")
            break

if __name__ == "__main__":
    main()



