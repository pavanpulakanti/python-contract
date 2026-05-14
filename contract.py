# Contact Book using Python

contacts = []

# Function to add contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "Name": name,
        "Phone": phone,
        "Email": email,
        "Address": address
    }

    contacts.append(contact)
    print("✅ Contact Added Successfully!\n")


# Function to view contacts
def view_contacts():
    if not contacts:
        print("⚠ No Contacts Found!\n")
        return

    print("\n----- Contact List -----")
    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print(f"Name    : {contact['Name']}")
        print(f"Phone   : {contact['Phone']}")
        print(f"Email   : {contact['Email']}")
        print(f"Address : {contact['Address']}")
    print()


# Function to search contact
def search_contact():
    search = input("Enter Name or Phone Number to Search: ")

    found = False
    for contact in contacts:
        if search.lower() == contact["Name"].lower() or search == contact["Phone"]:
            print("\n✅ Contact Found")
            print(f"Name    : {contact['Name']}")
            print(f"Phone   : {contact['Phone']}")
            print(f"Email   : {contact['Email']}")
            print(f"Address : {contact['Address']}")
            found = True
            break

    if not found:
        print("❌ Contact Not Found!\n")


# Function to update contact
def update_contact():
    name = input("Enter Name of Contact to Update: ")

    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            print("Enter New Details")

            contact["Phone"] = input("New Phone: ")
            contact["Email"] = input("New Email: ")
            contact["Address"] = input("New Address: ")

            print("✅ Contact Updated Successfully!\n")
            return

    print("❌ Contact Not Found!\n")


# Function to delete contact
def delete_contact():
    name = input("Enter Name of Contact to Delete: ")

    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            contacts.remove(contact)
            print("✅ Contact Deleted Successfully!\n")
            return

    print("❌ Contact Not Found!\n")


# Main Menu
while True:
    print("===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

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
        print("📕 Exiting Contact Book...")
        break

    else:
        print("⚠ Invalid Choice! Try Again.\n")