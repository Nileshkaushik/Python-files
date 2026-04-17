from tkinter import *

root = Tk()

scroll = Scrollbar(root)
scroll.pack(side=RIGHT, fill=Y)

listbox = Listbox(root, yscrollcommand=scroll.set)
listbox.pack()

for i in range(20):
    listbox.insert(END, i)

scroll.config(command=listbox.yview)

root.mainloop()