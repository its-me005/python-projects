# 1. Contact add karo (naam + number)
# 2. Sab contacts dekho
# 3. Search karo naam se
# 4. File mein save ho — program band karo toh data rahe
# 5. Exit

students = []

def contact_add():
    try:
        name = input("Enter name : ")
        number = int(input("Enter the contact number :"))
               
    except ValueError:
        print("Invalid number")
        return
    
    student = {
        "name": name , 
        "contact": number

    }

    students.append(student)
    print("Name and Contact added successfully")
    
def view_contact():
    if not students:
        print("No student found")
        return
    
    for student in students:
        print(f"Name : {student['name']} Contact :{student['contact']}")

def search_name():
    if not students:
        print("No student found")
        return
    
    search = input("Enter the name for search :")
    found  = False
    for student in students :
        if student["name"] == search :
            print(f"Name : {student['name']} Contact :{student['contact']}")
            found = True

    if not found:
        print("No student found")

def file_save():
    with open("names.txt","w") as f :
        for student in students:
            f.write(f"Name : {student['name']}\n Contact :{student['contact']}")

# Yeh function add kar — aur program start pe call kar
def load_contacts():
    try:
        with open("names.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")
                students.append({"name": data[0], "contact": data[1]})
    except FileNotFoundError:
        pass

load_contacts()  # ← while loop se pehle

while True :
    print("1. Contact add karo (naam + number)")
    print("2. Sab contacts dekho")
    print("3. Search karo naam se")
    print("4. File mein save ho — program band karo toh data rahe")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        contact_add()


    elif choice == "2":
        view_contact()
    elif choice == "3":
        search_name()
    elif choice == "4":
        file_save()
    elif choice == "5":
        print("Exit")
        break

    else:
        print("Invalid number")
