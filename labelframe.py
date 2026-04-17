from tkinter import *

root = Tk()
root.title("LabelFrame Example")
root.geometry("300x200")

# Create LabelFrame
lf = LabelFrame(root, text="User Details", padx=10, pady=10)
lf.pack(padx=10, pady=10)

# Add widgets inside LabelFrame
Label(lf, text="Name").pack()
Entry(lf).pack()

root.mainloop()