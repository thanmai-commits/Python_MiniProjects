contacts = {
    "Thanmai" : '5513768986',
    "Venkateshwarlu" : '8446666148',
    "Shirisha" : '9975202088',
    "Bittu" : '9860001633',
    "Sai" : '8600630540' 
}

def show_menu ():
    print("\n--- Contact Book ---")
    print("1. Add")
    print("2. Search")
    print("3. Delete")
    print("4. Exit")

def add_contact (contacts):
    name = input("Enter the name: ").strip()
    Number = input("Enter the contact number: ").strip()
    if name and Number :
        contacts [name] = Number
    else:
        print("Error!, Name and Number cannot be Empty.")

    print(contacts)
    
def search_contact(contacts):
    name = input ("Enter the name you want to search: ").strip()
    Number = input("Enter the contact number: ").strip()
    if name or Number:
        print(f"Searching for {name} or {Number}")
    else:
        print("Error! Please enter the Name or Contact Number")

    for user_name, contact_number in contacts.items():
        if name == user_name or Number == contact_number:
            print(f"{user_name} : {contact_number}")
            continue
    print("User not found")


def delete_contact(contacts):
    name = input("Enter the name you want to delete: ")
    Number = input("Enter the contact number: ")
    if name or Number:
        print(f"Searching for {name} or {Number}")
    else:
        print("Error! Please enter the Name or Contact Number")

    for user_name, contact_number in contacts.items():
        if name == user_name or Number == contact_number:
           contacts.pop(user_name, contact_number)
           continue
    print(contacts)

while True:
    show_menu()
    choice = input("Enter the Service: ")
    match choice:
        case '1':
            add_contact(contacts)
        case '2':
            search_contact(contacts)
        case '3':
            delete_contact(contacts)
        case '4':
            break


