import json
import os

# JSON file to store contact data
CONTACT_FILE = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        return []
    with open(CONTACT_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


# Save contacts to JSON file
def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(contacts, file, indent=4)


# Add a new contact
def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()
    email = input("Enter email: ").strip()

    contacts = load_contacts()

    # Check if contact already exists
    for contact in contacts:
        if contact["phone"] == phone:
            print("Contact with this phone number already exists!")
            return

    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Contact added successfully!")


# View all contacts
def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- All Contacts ---")
    for c in contacts:
        print(f"Name: {c['name']}, Phone: {c['phone']}, Email: {c['email']}")
    print("---------------------\n")


# Search contact by name or phone
def search_contact():
    keyword = input("Enter name or phone to search: ").strip()
    contacts = load_contacts()

    found = [c for c in contacts if keyword.lower() in c["name"].lower() or keyword in c["phone"]]

    if found:
        print("\n--- Search Results ---")
        for c in found:
            print(f"Name: {c['name']}, Phone: {c['phone']}, Email: {c['email']}")
    else:
        print("No matching contact found.")


# Update a contact
def update_contact():
    phone = input("Enter the phone number of the contact to update: ").strip()
    contacts = load_contacts()

    for c in contacts:
        if c["phone"] == phone:
            print("Contact found! Enter new details (leave blank to keep unchanged).")

            new_name = input("New Name: ").strip()
            new_email = input("New Email: ").strip()

            if new_name:
                c["name"] = new_name
            if new_email:
                c["email"] = new_email

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found.")


# Delete a contact
def delete_contact():
    phone = input("Enter phone number of contact to delete: ").strip()
    contacts = load_contacts()

    new_list = [c for c in contacts if c["phone"] != phone]

    if len(new_list) == len(contacts):
        print("Contact not found.")
        return

    save_contacts(new_list)
    print("Contact deleted successfully!")


# Main Menu
def menu():
    while True:
        print("\n----- Contact Management System ----")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        choice = input("Choose an option (1-6): ")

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
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again.")


# Run the program
if __name__ == "__main__":
    menu()
