students = []
def find_student(student_id):
    for student in students:
        if student["student_id"] == student_id:
            return student
    return None
def create_student():
    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty")
        return
    if find_student(student_id):
        print("Student ID already exists")
        return
    name = input("Enter Student Name: ").strip()
    if not name:
        print("Student Name cannot be empty")
        return
    age = input("Enter Age: ").strip()
    department = input("Enter Department: ").strip()
    email = input("Enter Email: ").strip()
    marks = input("Enter Marks: ").strip()
    student = {
        "student_id": student_id,
        "name": name,
        "age": age,
        "department": department,
        "email": email,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully")
def read_students():
    if not students:
        print("No students found")
        return
    for student in students:
        print("\nStudent ID:", student["student_id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Department:", student["department"])
        print("Email:", student["email"])
        print("Marks:", student["marks"])
def update_student():
    student_id = input("Enter Student ID to update: ").strip()
    if not student_id:
        print("Student ID cannot be empty")
        return
    student = find_student(student_id)
    if student is None:
        print("Student not found")
        return
    name = input("Enter new name: ").strip()
    if not name:
        print("Student Name cannot be empty")
        return
    student["name"] = name
    print("Student updated successfully")
def search_student():
    student_id = input("Enter Student ID to search: ").strip()
    if not student_id:
        print("Student ID cannot be empty")
        return
    student = find_student(student_id)
    if student is None:
        print("Student not found")
        return
    print("\nStudent Details:")
    for key, value in student.items():
        print(key, ":", value)
def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()
    if not student_id:
        print("Student ID cannot be empty")
        return
    student = find_student(student_id)
    if student is None:
        print("Student not found")
        return
    students.remove(student)
    print("Student deleted successfully")
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Create Student")
    print("2. Read Students")
    print("3. Update Student")
    print("4. Search Student")
    print("5. Delete Student")
    print("6. Exit")
    choice = input("Enter your choice: ").strip()
    if choice == "1":
        create_student()
    elif choice == "2":
        read_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        search_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Program ended")
        break
    else:
        print("Invalid choice")
