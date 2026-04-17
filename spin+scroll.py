from tkinter import *

root = Tk()
root.geometry("250x200")

# Scrollbar
scroll = Scrollbar(root)
scroll.pack(side=RIGHT, fill=Y)

# Listbox (scrollable container)
listbox = Listbox(root, yscrollcommand=scroll.set)
listbox.pack(fill=BOTH, expand=True)

# Add Spinbox values inside list
for i in range(10):
    listbox.insert(END, f"Spinbox {i+1}")

scroll.config(command=listbox.yview)

root.mainloop()