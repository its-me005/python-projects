
class Contact():
    def __init__(self,name,number):
        self.number = number
        self.name = name

    def show(self):
        print("Name :", self.name)
        print("Contact :", self.number)





contact = []

def contact_add():
    try:
        name = input("Enter name : ")
        number = int(input("Enter the contact number :"))
               
    except ValueError:
        print("Invalid number")
        return
    c = Contact(name,number)
    contact.append(c)



    
def view_contact():
    if not contact:
        print("No contact found")
        return
    
    for s in contact:
        s.show()
        


def search_name():
    if not contact:
        print("No contact found")
        return
    
    search = input("Enter the name for search :")
    found  = False
    for s in contact :
        if s.name == search :
            s.show()
            
            found = True

    if not found:
        print("No student found")




while True :
    print("1. Contact add karo (naam + number)")
    print("2. Sab contacts dekho")
    print("3. Search karo naam se")
    
    print("4. Exit")

    choice = input("Enter your choice: ")

    

    if choice == "1":
        contact_add()


    elif choice == "2":
        view_contact()
    elif choice == "3":
        search_name()
    
    elif choice == "4":
        print("Exit")
        break

    else:
        print("Invalid number")
