from tkinter import *

root = Tk()
root.title("Main Window")

top = Toplevel(root)
top.title("Second Window")

Label(top, text="This is Toplevel window").pack()

root.mainloop()