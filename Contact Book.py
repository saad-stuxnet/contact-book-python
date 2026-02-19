contact = [] #its a empty list jo k saare contact ko store kregi

def add_contact(): #function bnaya contact ko add krne k lliye
    name = input("Enter Contact Name :- ")  #user se naam liye uska
    age = input("Enter Age :- ")  #user se age li uski 
    course = input("Enter Course :- ")   #user se course liye uska 

    contact = {
        "name": name,
        "age": age,
        "course": course,
    }                                #ek tuple bna k contact ki info ko usi jgh store kr diya 
    contact.append(contact)         #us info k thrugh contact ko add krwaya append function add krne k liye use hota hai
    print("Contact added succesfully!\n")

def show_contact():  #function bnaaya contact ko btane k liye 
    if not contact:       #agr contact nhi ho 
        print("No contacts Found!\n")  #to btayga contact nhi hai 
        return #return kra diya wps
    for i , contact in enumerate(contact, start=1):        
        print(f"{i}. Name: {contact["name"]}, Age: {contact['age']}, Course: {contact['course']}")
    print()

def search_contact():
    name = input("enter the name for searching contact:- ")

    for contact in contact:
        if contact["name"] . lower() == name.lower():
            print("Contact Found:", contact, "\n")
    print("contact not found.\n")

def delete_contact():
    name = input("enter name to delete:- ")      
    for contact in contact:
        if contact["name"] . lower() == name.lower():
            contact.remove(contact)
            print("contact deleted successfully!\n")
    print("contact not found \n")

while True:
    print("============== contact Manager ==============")
    print("1. Add contact")
    print("2. Show contact") 
    print("3. Search contact") 
    print("4. Delete contact")
    print("5. Exit")

    choice = input("enter the choice: ") 
    if choice == "1":
        add_contact()
    elif choice == "2":
        show_contact()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Goodbye!")
        break 
    else:
        print("Invalid Choice\n")    
