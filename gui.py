
from tkinter import *
from tkinter import messagebox
from contact import Contact

obj = Contact()

# ---------------- Functions ---------------- #

def show_contacts():
    contact_list.delete(0, END)

    for contact in obj.view_contacts():
        contact_list.insert(
            END,
            f"{contact['name']} | {contact['phone']} | {contact['email']}"
        )


def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()

    obj.add_contact(name, phone, email)

    show_contacts()

    messagebox.showinfo("Success", "Contact Added")

    clear_fields()


def find_contact():
    phone = search_entry.get()

    contact = obj.find_contact(phone)

    if contact:

        old_phone_entry.delete(0, END)
        name_entry.delete(0, END)
        phone_entry.delete(0, END)
        email_entry.delete(0, END)

        old_phone_entry.insert(0, contact["phone"])
        name_entry.insert(0, contact["name"])
        phone_entry.insert(0, contact["phone"])
        email_entry.insert(0, contact["email"])

        messagebox.showinfo("Success", "Contact Found")

    else:
        messagebox.showerror("Error", "Contact Not Found")


def update_contact():

    success = obj.update_contact(
        old_phone_entry.get(),
        name_entry.get(),
        email_entry.get(),
        phone_entry.get()
    )

    if success:
        show_contacts()
        messagebox.showinfo("Success", "Contact Updated")
        clear_fields()
    else:
        messagebox.showerror("Error", "Contact Not Found")


def delete_contact():

    phone = search_entry.get()

    if obj.delete_contact(phone):
        show_contacts()
        messagebox.showinfo("Success", "Contact Deleted")
        clear_fields()
    else:
        messagebox.showerror("Error", "Contact Not Found")


def clear_fields():
    name_entry.delete(0, END)
    phone_entry.delete(0, END)
    email_entry.delete(0, END)
    old_phone_entry.delete(0, END)
    search_entry.delete(0, END)


# ---------------- GUI ---------------- #

root = Tk()
root.title("Contact Management System")
root.geometry("700x500")

Label(
    root,
    text="CONTACT MANAGEMENT SYSTEM",
    font=("Arial", 16, "bold")
).pack(pady=10)

# Search Section

Label(root, text="Find Contact By Phone").pack()

search_entry = Entry(root, width=30)
search_entry.pack()

Button(
    root,
    text="Find Contact",
    command=find_contact
).pack(pady=5)

# Update Section

Label(root, text="Old Phone Number").pack()
old_phone_entry = Entry(root, width=30)
old_phone_entry.pack()

Label(root, text="Name").pack()
name_entry = Entry(root, width=30)
name_entry.pack()

Label(root, text="Phone Number").pack()
phone_entry = Entry(root, width=30)
phone_entry.pack()

Label(root, text="Email").pack()
email_entry = Entry(root, width=30)
email_entry.pack()

# Buttons

frame = Frame(root)
frame.pack(pady=10)

Button(
    frame,
    text="Add Contact",
    width=15,
    command=add_contact
).grid(row=0, column=0, padx=5)

Button(
    frame,
    text="Update Contact",
    width=15,
    command=update_contact
).grid(row=0, column=1, padx=5)

Button(
    frame,
    text="Delete Contact",
    width=15,
    command=delete_contact
).grid(row=0, column=2, padx=5)

# Contact Records

Label(
    root,
    text="Contact Records",
    font=("Arial", 12, "bold")
).pack()

contact_list = Listbox(root, width=80, height=12)
contact_list.pack(pady=10)

show_contacts()

root.mainloop()