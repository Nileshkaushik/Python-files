from tkinter import *

root = Tk()
root.title("Button Click Example")

def show_msg():
    label.config(text="Button Clicked!")

Button(root, text="Click Me", bg="blue", fg="white",
       command=show_msg).pack(fill=X, pady=10)

label = Label(root, text="")
label.pack(pady=10)

root.mainloop()