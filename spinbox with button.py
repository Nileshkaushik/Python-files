from tkinter import *

def show():
    print(spin.get())

root = Tk()
root.title("Spinbox with Button")

spin = Spinbox(root, from_=1, to=5)
spin.pack()

btn = Button(root, text="Show Value", command=show)
btn.pack()

root.mainloop()