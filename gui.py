import tkinter as tk
import os

# Dictionary to store contacts
contacts = {}

file_path= "myfile.txt"

if os.path.exists(file_path):
    with open(file_path ,"r") as f:
        for line in f:
            parts = line.strip().split(":")
            if len(parts) == 2:
                name,number = parts
                contacts[name] = number

root = tk.Tk()
root.title("Contact Book")

# --- Labels and Entry Boxes ---
label_name = tk.Label(root, text="Name:")
label_name.pack()

entry_name = tk.Entry(root)
entry_name.pack()

label_number = tk.Label(root, text="Number:")
label_number.pack()

entry_number = tk.Entry(root)
entry_number.pack()

# --- Status Label (to show messages) ---
status_label = tk.Label(root, text="", fg="blue")
status_label.pack()

# --- Listbox to display contacts ---
listbox = tk.Listbox(root, width=40)
listbox.pack(pady=10)

# --- Save contacts to file ---
def save_contacts():
    with open(file_path, "w") as f:
        for name, number in contacts.items():
            f.write(name + ":" + number + "\n")

# --- Function to Add Contact ---
def add_contact():
    name = entry_name.get()
    number = entry_number.get()

    if name and number:  # if both are not empty
        contacts[name] = number
        save_contacts()   # <--- SAVE IMMEDIATELY
        status_label.config(text=f"Added: {name} - {number}")
        entry_name.delete(0, tk.END)  # clear input
        entry_number.delete(0, tk.END)
    else:
        status_label.config(text="Please enter both Name and Number!", fg="red")

# --- Function to View Contacts ---
def view_contacts():
    listbox.delete(0, tk.END)  # clear the listbox first
    if contacts:
        for name, number in contacts.items():
            listbox.insert(tk.END, f"{name}: {number}")
    else:
        listbox.insert(tk.END, "No contacts saved")

# --- Button to Add Contact ---
button_add = tk.Button(root, text="Add Contact", command=add_contact)
button_add.pack()


button_view = tk.Button(root, text="View Contacts", command=view_contacts)
button_view.pack(pady=5)

root.mainloop()
