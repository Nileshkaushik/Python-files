from tkinter import *

root = Tk()

scroll = Scrollbar(root)
scroll.pack(side=RIGHT, fill=Y)

text = Text(root, yscrollcommand=scroll.set)
text.pack()

scroll.config(command=text.yview)

root.mainloop()