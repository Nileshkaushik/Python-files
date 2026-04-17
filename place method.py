from tkinter import *

root = Tk()
root.title("Place() Demonstration")
root.geometry("400x300")

# Top label
label_top = Label(root, text="Top", bg="lightblue")
label_top.place(x=150, y=10)

# Bottom label
label_bottom = Label(root, text="Bottom", bg="lightgreen")
label_bottom.place(x=150, y=260)

# Left label
label_left = Label(root, text="Left", bg="orange")
label_left.place(x=10, y=120)

# Right label
label_right = Label(root, text="Right", bg="pink")
label_right.place(x=340, y=120)

# Center label
label_center = Label(root, text="Center", bg="yellow")
label_center.place(x=160, y=130)

root.mainloop()