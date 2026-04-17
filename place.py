from tkinter import *

root = Tk()

Label(root, text="Username").place(x=50, y=50)
Entry(root).place(x=150, y=50)

Label(root, text="Password").place(x=50, y=100)
Entry(root).place(x=150, y=100)

root.mainloop()