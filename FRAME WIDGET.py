from tkinter import *

root = Tk()
root.title("Frame Example")

frame = Frame(root, bg="lightblue", bd=5)
frame.pack()

label = Label(frame, text="Inside Frame")
label.pack()

root.mainloop()