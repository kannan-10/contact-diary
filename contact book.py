import json
import os

CONTACT_FILE = "contacts.json"

# Load contacts
def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        return []
    with open(CONTACT_FILE, "r") as file:
        return json.load(file)

# Save contacts
def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

# Add contact
def add_contact():
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone: ").strip()
    email = input("Enter Email: ").strip()

    contacts = load_contacts()
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Contact added successfully!\n")

# View contacts
def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found!\n")
        return
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} | {contact['phone']} | {contact['email']}")
    print()

# Search by name
def search_contact():
    name = input("Enter name to search: ").strip().lower()
    contacts = load_contacts()
    for contact in contacts:
        if contact['name'].lower() == name:
            print(f"Found: {contact['name']} | {contact['phone']} | {contact['email']}\n")
            return
    print("Contact not found!\n")

# Update contact
def update_contact():
    name = input("Enter name to update: ").strip().lower()
    contacts = load_contacts()
    
    for contact in contacts:
        if contact['name'].lower() == name:
            contact['phone'] = input("Enter new phone: ").strip()
            contact['email'] = input("Enter new email: ").strip()
            save_contacts(contacts)
            print("Contact updated successfully!\n")
            return

    print("Contact not found!\n")

# Delete contact
def delete_contact():
    name = input("Enter name to delete: ").strip().lower()
    contacts = load_contacts()
    
    updated_contacts = [c for c in contacts if c['name'].lower() != name]
    
    if len(updated_contacts) != len(contacts):
        save_contacts(updated_contacts)
        print("Contact deleted successfully!\n")
    else:
        print("Contact not found!\n")

# Menu Loop
def main():
    while True:
        print("📒 Contact Book")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Thanks for using Contact Book! 👋")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
