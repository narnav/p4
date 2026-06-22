import os
import xml.etree.ElementTree as ET
import pandas as pd

FILE = "contacts.xml"


# ---------------------------
# INIT XML IF NOT EXISTS
# ---------------------------
def init_file():
    if not os.path.exists(FILE):
        root = ET.Element("contacts")
        tree = ET.ElementTree(root)
        tree.write(FILE)


# ---------------------------
# LOAD XML → LIST OF DICTS
# ---------------------------
def load_contacts():
    tree = ET.parse(FILE)
    root = tree.getroot()

    contacts = []
    for c in root.findall("contact"):
        contacts.append({
            "id": c.find("id").text,
            "name": c.find("name").text,
            "phone": c.find("phone").text,
            "email": c.find("email").text,
        })
    return contacts


# ---------------------------
# SAVE LIST → XML
# ---------------------------
def save_contacts(contacts):
    root = ET.Element("contacts")

    for c in contacts:
        contact = ET.SubElement(root, "contact")
        for k, v in c.items():
            elem = ET.SubElement(contact, k)
            elem.text = str(v)

    ET.ElementTree(root).write(FILE)


# ---------------------------
# SHOW CONTACTS (PANDAS)
# ---------------------------
def show_contacts():
    contacts = load_contacts()
    if not contacts:
        print("\nNo contacts found.\n")
        return

    df = pd.DataFrame(contacts)
    print("\n", df, "\n")


# ---------------------------
# ADD CONTACT
# ---------------------------
def add_contact():
    contacts = load_contacts()

    new = {
        "id": input("ID: "),
        "name": input("Name: "),
        "phone": input("Phone: "),
        "email": input("Email: "),
    }

    # check duplicate ID
    for c in contacts:
        if c["id"] == new["id"]:
            print("❌ ID already exists!")
            return

    contacts.append(new)
    save_contacts(contacts)
    print("✅ Contact added")


# ---------------------------
# UPDATE CONTACT
# ---------------------------
def update_contact():
    contacts = load_contacts()
    cid = input("Enter ID to update: ")

    for c in contacts:
        if c["id"] == cid:
            print("Leave empty to keep current value")

            c["name"] = input(f"Name ({c['name']}): ") or c["name"]
            c["phone"] = input(f"Phone ({c['phone']}): ") or c["phone"]
            c["email"] = input(f"Email ({c['email']}): ") or c["email"]

            save_contacts(contacts)
            print("✅ Updated")
            return

    print("❌ Contact not found")


# ---------------------------
# DELETE CONTACT
# ---------------------------
def delete_contact():
    contacts = load_contacts()
    cid = input("Enter ID to delete: ")

    new_contacts = [c for c in contacts if c["id"] != cid]

    if len(new_contacts) == len(contacts):
        print("❌ Not found")
        return

    save_contacts(new_contacts)
    print("🗑 Deleted")


# ---------------------------
# MENU
# ---------------------------
def menu():
    init_file()

    while True:
        print("""
====================
 CONTACT MANAGER
====================
1. Show contacts
2. Add contact
3. Update contact
4. Delete contact
5. Exit
""")

        choice = input("Choose: ")

        if choice == "1":
            show_contacts()
        elif choice == "2":
            add_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    menu()