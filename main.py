from contact import Contact 
def main():
    obj = Contact() 
    while True:
        print("\nWhat would you like to do?")
        print("1. Add a New Contact")
        print("2. View Your Contacts")
        print("3. Find a Contact")
        print("4. Update a Contact")
        print("5. Delete a Contact")
        print("6. Exit the Program")

        choice = input("Choose an option (1-6): ")
        if choice == "1":
            name = input("Enter Name: ")
            phone = input("Enter Phone Number: ")
            email = input("Enter Email: ")
            obj.add_contact(name, phone, email)
            print("Contact added successfully.")
        elif choice == "2":
            contacts = obj.view_contacts()
            if contacts:
                print("Your Contacts:")
                for contact in contacts:
                    print(f"Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
            else:
                print("No contacts found.")
        elif choice == "3":
            phone = input("Enter the phone number to search: ")
            contact = obj.find_contact(phone)
            if contact:
                print(f"Found Contact - Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
            else:
                print("Contact not found.")
        elif choice == "4":
            old_phone = input("Enter the phone number of the contact to update: ")
            new_name = input("Enter the new Name: ")
            new_email = input("Enter the new Email: ")
            new_phone = input("Enter the new Phone Number: ")
            if obj.update_contact(old_phone, new_name, new_email, new_phone):
                print("Contact updated successfully.")
            else:
                print("Contact not found.")
        elif choice == "5":
            phone = input("Enter the phone number of the contact to delete: ")
            if obj.delete_contact(phone):
                print("Contact deleted successfully.")
            else:
                print("Contact not found.")
        elif choice == "6":
            print("Have a nice day")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
