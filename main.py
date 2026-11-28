
import json

def read_contacts():
    try:
        with open('contacts.json', 'r') as f:
            data = json.load(f)
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_contacts():
    with open('contacts.json', 'w') as f:
        json.dump(contacts, f, indent=4)

contacts = read_contacts()

def add_contact():
    name = input("Enter the name: ").strip()
    phone = input("Enter the phone number: ").strip()
    email = input("Enter the email address: ").strip()

    contact = {
        "Name": name,
        "Phone": phone,
        "Email": email
    }

    contacts.append(contact)
    save_contacts()
    print("\nContact added successfully!")

def search_contact():
    name = input("Enter the name to search: ").strip().lower()
    found = False

    for contact in contacts:
        if name in contact["Name"].lower():
            print(f"Name: {contact['Name']}, Phone: {contact['Phone']}, Email: {contact['Email']}")
            found = True

    if not found:
        print("Contact not found.")

def edit_contact():
    name = input("Enter the name of the contact to edit: ").strip().lower()

    for contact in contacts:
        if name == contact["Name"].lower():
            print(f"Current details for {contact['Name']}:")
            print(f"Phone: {contact['Phone']}")
            print(f"Email: {contact['Email']}")

            contact["Name"] = input("Enter the new name: ").strip()
            contact["Phone"] = input("Enter the new phone number: ").strip()
            contact["Email"] = input("Enter the new email address: ").strip()

            save_contacts()
            print("\nContact updated successfully!")
            return

    print("Contact not found.")

def delete_contact():
    name = input("Enter the name of the contact to delete: ").strip().lower()

    for contact in contacts:
        if name == contact["Name"].lower():
            contacts.remove(contact)
            save_contacts()
            print("\nContact deleted successfully!")
            return

    print("Contact not found.")

def show_contacts():
    if not contacts:
        print("\nNo contacts available.")
        return

    print("\nAll Contacts:")
    for contact in contacts:
        print(f"\nName: {contact['Name']}")
        print(f"Phone: {contact['Phone']}")
        print(f"Email: {contact['Email']}")

print("\n--- Welcome to the Contact Management System! ---")

while True:
    print("\n1. Add Contact")
    print("2. Search Contact")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. Show All Contacts")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice (1-6): "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1:
        add_contact()
    elif choice == 2:
        search_contact()
    elif choice == 3:
        edit_contact()
    elif choice == 4:
        delete_contact()
    elif choice == 5:
        show_contacts()
    elif choice == 6:
        print("Exiting the program. Thank you!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")