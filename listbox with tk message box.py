from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Listbox Example")

# create listbox
lb = Listbox(root)
lb.pack()

# add items
lb.insert(1, "Python")
lb.insert(2, "Java")
lb.insert(3, "C++")

# function
def show():
    item = lb.get(lb.curselection())
    messagebox.showinfo("Selected", item)

# button
Button(root, text="Show", command=show).pack()

root.mainloop()