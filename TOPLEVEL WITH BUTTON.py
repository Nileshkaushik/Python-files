from tkinter import *

root = Tk()
root.title("Main Window")

top = Toplevel(root)
top.title("Toplevel Window")

btn = Button(top, text="Click Me")
btn.pack()

root.mainloop()