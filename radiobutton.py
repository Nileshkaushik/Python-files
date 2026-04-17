from tkinter import *

root = Tk()
root.title("Radiobutton Example")
root.geometry("300x200")

# Variable to store selection
var = IntVar()

# Radiobuttons
r1 = Radiobutton(root, text="Male", variable=var, value=1)
r2 = Radiobutton(root, text="Female", variable=var, value=2)

r1.pack()
r2.pack()

root.mainloop()