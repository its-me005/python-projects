# Student Management System

students = []


def add_student():
    try:
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        marks = int(input("Enter Marks: "))

    except ValueError:
        print("Please enter valid numbers.")
        return

    student = {
        "roll": roll ,
        "name": name,
        "age": age,
        "marks": marks
    }

    for student in students:
        if roll == student["roll"]:
            print("Roll Number already exists.")
            return

    students.append(student)
    save_students()
    print("Student added successfully.\n")


def view_students():

    if not students:
        print("No students found.\n")
        return

    print("\n------ Student List ------")

    for student in students:
        print(f"Roll No : {student['roll']}")
        print(f"Name  : {student['name']}")
        print(f"Age   : {student['age']}")
        print(f"Marks : {student['marks']}")
        print("--------------------------")

def search_student():
    roll = int(input("Enter roll number :"))

    found = False
    for student in students:
    
        if roll == student["roll"]:

            print(f"Roll : {student['roll']}")
            print(f"Name : {student['name']}")
            print(f"Age : {student['age']}")
            print(f"Marks : {student['marks']}")
            found = True
            break
    
    if not found:
        print("Student not found")    

def delete_student():
    if not students:
        print("No students found.")
        return
    roll = int(input("Enter roll number for delete :"))
    
    found = False
    for student in students :
       
        

        if  roll == student["roll"]:
            students.remove(student)
            save_students()
            print("Student deleted successfully.")
            found = True
            break

    if not found :
        print("Student not found ")

def update_student():
    if not students:
        print("No students found.")
        return
    new_roll = int(input("Enter roll number for update details roll/age/marks :"))

    for s in students:
       if s["roll"] == new_roll and s != student:
            print("Roll Number already exists.")
            return
    
    found = False
    for student in students :
        if  new_roll == student["roll"]:
            found = True
            try :
                roll = int(input("Enter roll to change :"))
                ages = int(input("Enter the age :"))
                mark = int(input("Enter the marks :"))
                student["roll"] = roll
                student["age"] = ages
                student["marks"] = mark
                save_students()

            except ValueError:
                print("Please enter the valid number ")
                break

            print(f"Name : {student['name']}")
            print(f"Age : {student['age']}")
            print(f"Marks : {student['marks']}")
            
            break
    
    if not found :
        print("Student not found ")


def total_student():
    
        if len(students) == 0:
            print("No student found")

        else :
            print(f"Total student :{len(students)}")

def highest_marks():

    if not students:
        print("No students found.")
        return

    highest = students[0]

    for student in students:

        if student["marks"] > highest["marks"]:
            highest = student

    print("\nHighest Marks Student")
    print(f"Name : {highest['name']}")
    print(f"Age : {highest['age']}")
    print(f"Marks : {highest['marks']}")

def average_marks():
    if not students:
        print("No students found.")
        return
    
    total = 0 
    for student in students :
        total += student["marks"]
    result = total/ len(students)
    print(f"Average marks :{result}")

def lowest_marks():
    if not students :
        print("No students found.")
        return
    
    lowest  = students[0]
    for student in students :
        if student["marks"] < lowest["marks"]:
            lowest = student

    print("\nLowest Marks Student")
    print(f"Name : {lowest['name']}")
    print(f"Age : {lowest['age']}")
    print(f"Marks : {lowest['marks']}")

def pass_fail():
    if not students :
        print("No students found.")
        return
    
    print("Pass student")
    print("------------")

    for student in students :
        if student["marks"] >= 40 :
            
            
            print(student["name"])
    
    print("Fail student")
    print("------------")

    for student in students :
        if student["marks"] < 40 :
           
           
           print(student["name"])

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    elif marks >= 50:
        return "E"
    else:
        return "F"

def grade_calculate():
    if not students:
        print("No student found")
        return
    
    print("Student Grades")
    print("--------------")

    for student in students :
        grade = get_grade(student["marks"])
        print(f"{student['name']} : {grade}")

def save_students():
    
    with open("students.txt","w") as f :

        for student in students :

            f.write(f"{student['roll']},{student['name']},{student['age']},{student['marks']}\n")


def load_students():
    try:
        with open("students.txt","r") as f :
            lines = f.readlines()
            for line in lines:
                line = line.strip()
                data = line.split(",")
                student = {
                   "roll": int(data[0]),
                   "name": data[1],
                   "age": int(data[2]),
                   "marks": int(data[3])
                }
                students.append(student)

    except FileNotFoundError:
        pass

load_students()

def sort_name():
    if not students :
        print("No student found")
        return
    
    students.sort(key = lambda student : student["name"])

    for student in students :
        print(f"Name  : {student['name']}")
        print(f"Age   : {student['age']}")
        print(f"Marks : {student['marks']}")
        print("---------------------")

def sort_age():
    if not students :
        print("No student found")
        return
    
    students.sort(key = lambda student : student["age"])

    for student in students :
        print(f"Name  : {student['name']}")
        print(f"Age   : {student['age']}")
        print(f"Marks : {student['marks']}")
        print("---------------------")

def sort_marks():
    if not students :
        print("No student found")
        return
    
    students.sort(key = lambda student : student["marks"] , reverse = True)

    for student in students :
        print(f"Name  : {student['name']}")
        print(f"Age   : {student['age']}")
        print(f"Marks : {student['marks']}")
        print("---------------------")

def top_3_students():
    if not students :
        print("No student found")
        return
    
    students.sort(key = lambda student : student["marks"] , reverse = True)
    
    top_students = students[:3]
    print("🏆 Top 3 Students")
    print("-----------------")

    for i, student in enumerate(top_students, start=1):
            print(f"Rank  : {i}")
            print(f"Name  : {student['name']}")
            print(f"Age   : {student['age']}")
            print(f"Marks : {student['marks']}")
            print("----------------------")

def bottom_3_students():
    if not students :
        print("No student found")
        return
    
    students.sort(key = lambda student : student["marks"] )
    
    bottom_students = students[:3]
    print("🏆 Lowest 3 Students")
    print("-----------------")

    for i, student in enumerate(bottom_students, start=1):
            print(f"Rank  : {i}")
            print(f"Name  : {student['name']}")
            print(f"Age   : {student['age']}")
            print(f"Marks : {student['marks']}")
            print("----------------------")

def report_card():
    if not students:
        print("No students found.")
        return

    roll = int(input("Enter Roll Number: "))

    found = False

    for student in students:
        if roll == student["roll"]:

            grade = get_grade(student["marks"])

            if student["marks"] >= 40:
                status = "Pass"
            else:
                status = "Fail"

            print("========================")
            print("  Student Report Card")
            print("========================")
            print(f"Roll No : {student['roll']}")
            print(f"Name    : {student['name']}")
            print(f"Age     : {student['age']}")
            print(f"Marks   : {student['marks']}")
            print(f"Grade   : {grade}")
            print(f"Status  : {status}")
            print("========================")

            found = True
            break

    if not found:
        print("Student not found.")

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3.Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Total Student")
    print("7. Highest marks")
    print("8. Average marks")
    print("9. Lowest marks")
    print("10. Pass/Fail Student")
    print("11. Grade Calculate")
    print("12. Sort by name")
    print("13. Sort by age")
    print("14. Sort by marks")
    print("15. Highest marks of top 3 student")
    print("16. Lowest marks of top 3 student")
    print("17. Report Card")
    print("18. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        update_student()

    elif choice == "6":
        total_student()

    elif choice == "7":
        highest_marks()

    elif choice == "8":
        average_marks()

    elif choice == "9":
        lowest_marks()

    elif choice == "10":
        pass_fail()
    
    elif choice == "11":
        grade_calculate()

    elif choice =="12":
        sort_name()

    elif choice == "13":
        sort_age()

    elif choice == "14":
        sort_marks()

    elif choice == "15":
        top_3_students()

    elif choice == "16":
        bottom_3_students()

    elif choice == "17":
        report_card()

    elif choice == "18":
        save_students()
        
        print("Program Ended.")
        break

    else:
        print("Invalid Choice. Please try again.")


