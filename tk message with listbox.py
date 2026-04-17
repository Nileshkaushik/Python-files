from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Listbox with MessageBox")
root.geometry("300x250")

# Listbox
listbox = Listbox(root, height=6)
listbox.pack(pady=10)

# Insert items
items = ["Python", "Java", "C", "C++", "HTML", "Tkinter"]
for item in items:
    listbox.insert(END, item)

# Function to show messagebox
def show_selected():
    selected = listbox.curselection()
    
    if not selected:
        messagebox.showwarning("Warning", "Please select an item")
    else:
        value = listbox.get(selected)
        messagebox.showinfo("Selected Item", "You selected: " + value)

# Button
btn = Button(root, text="Show Selection", command=show_selected)
btn.pack(pady=10)

root.mainloop()