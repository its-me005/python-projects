from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["student_app"]
students = db["students"]

def add_student():
    try :
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        marks = int(input("Enter marks: "))
    
    except ValueError:
        print("Invalid")
        return

    student = {
        "name": name ,
        "age": age ,
        "marks": marks
    }
    
    students.insert_one(student)
    print("Student added !")

def view_student():
    student_s = students.find()
    
    found = False
    for student in student_s:
        print(f"Name: {student['name']} | Age: {student['age']} | Marks: {student['marks']}")
        found = True    
    
    if not found:
        print("No students found!")

def search_student():
    name = input("Enter the name for search: ")
    student = students.find_one({"name": name})
    
    if student:  # ← mila toh print karo
        print(f"Name: {student['name']} | Age: {student['age']} | Marks: {student['marks']}")
    else:        # ← nahi mila
        print("Student not found!")

def delete_student():
    name = input("Enter the name for delete: ")
    
    
    result = students.delete_one({"name": name})

    if result.deleted_count > 0:  # ← kitne delete hue
       print("Student deleted successfully!")
    else:
       print("Student not found!")


while True :


    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3.Search Student")
    print("4. Delete Student")
    print("5.Exit")

    choice = input("Enter your choice :" )

    if choice == "1":
        add_student()

    elif choice == "2":
        view_student()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Exit")
        break

    else:
        print("Invalid number")