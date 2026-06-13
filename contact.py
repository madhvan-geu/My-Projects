class Contact:
    def __init__(self, filename='contacts.txt'):
        self.filename = filename
        self.contacts = self.load_contacts()

    def load_contacts(self):
        contacts = []
        try:
            with open(self.filename, 'r') as file:
                for line in file:
                    name, phone, email = line.strip().split(',')
                    contacts.append({"name": name, "phone": phone, "email": email})
        except FileNotFoundError:
            pass 
        return contacts

    def save_contacts(self):
        with open(self.filename, 'w') as file:
            for contact in self.contacts:
                file.write(f"{contact['name']},{contact['phone']},{contact['email']}\n")

    def add_contact(self, name, phone, email):
        self.contacts.append({"name": name, "phone": phone, "email": email})
        self.save_contacts()  # Save changes to the file

    def view_contacts(self):
        return self.contacts

    def find_contact(self, phone):
        for contact in self.contacts:
            if contact["phone"] == phone:
                return contact
        return None  

    def update_contact(self, old_phone, new_name, new_email, new_phone):
        for contact in self.contacts:
            if contact["phone"] == old_phone:
                contact["name"] = new_name  
                contact["email"] = new_email  
                contact["phone"] = new_phone  
                self.save_contacts()  
                return True  
        return False  

    def delete_contact(self, phone):
        for contact in self.contacts:
            if contact["phone"] == phone:
                self.contacts.remove(contact)  
                self.save_contacts()  
                return True 
        return False 
