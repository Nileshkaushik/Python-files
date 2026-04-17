from tkinter import *

root = Tk()
root.title("Pack Layout Example")

Label(root, text="Welcome to GUI", bg="yellow").pack(fill=X, pady=10)

Button(root, text="OK", bg="green", fg="white").pack(pady=5)
Button(root, text="Cancel", bg="red", fg="white").pack(pady=5)

root.mainloop()