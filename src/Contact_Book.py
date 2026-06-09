def show_menu():
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. Exit")

def find_key_by_number(contacts, number):
    for name, contact_number in contacts.items():
        if contact_number == number:
            return name
    return None

def add_contact(contacts):
    name = input("Enter name: ").strip()
    number = input("Enter number: ").strip()
    if name and number:
        if name in contacts:
            print("Contact already exists!")
        else:
            contacts[name] = number
            print(f"Added {name}.")
    else:
        print("Error: Fields cannot be empty.")

def search_contact(contacts):
    query = input("Enter name or number to search: ").strip()
    if query in contacts:
        print(f"Found: {query} : {contacts[query]}")
    else:
        name = find_key_by_number(contacts, query)
        print(f"Found: {name} : {contacts[name]}" if name else "User not found.")

def delete_contact(contacts):
    query = input("Enter name or number to delete: ").strip()
    target = query if query in contacts else find_key_by_number(contacts, query)
    
    if target:
        contacts.pop(target)
        print(f"Deleted {target}.")
    else:
        print("User not found.")

def main():
    contacts = {"Thanmai": '5513768986', "Venkateshwarlu": '8446666148'}
    while True:
        show_menu()
        choice = input("Select an option: ")
        match choice:
            case '1': add_contact(contacts)
            case '2': search_contact(contacts)
            case '3': delete_contact(contacts)
            case '4': break
            case _: print("Invalid choice.")

if __name__ == "__main__":
    main()