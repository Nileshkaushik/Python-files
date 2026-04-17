from tkinter import *

root = Tk()
root.title("Pack() Demonstration")
root.geometry("400x300")

# Top widget (default pack - vertical)
label_top = Label(root, text="Top (Default Pack)", bg="lightblue")
label_top.pack()

# Bottom widget
label_bottom = Label(root, text="Bottom", bg="lightgreen")
label_bottom.pack(side=BOTTOM)

# Left widget (horizontal arrangement)
label_left = Label(root, text="Left", bg="orange")
label_left.pack(side=LEFT, fill=Y)

# Right widget
label_right = Label(root, text="Right", bg="pink")
label_right.pack(side=RIGHT, fill=Y)

# Center widget (expand + fill)
label_center = Label(root, text="Center (Expand + Fill)", bg="yellow")
label_center.pack(expand=True, fill=BOTH)

root.mainloop()