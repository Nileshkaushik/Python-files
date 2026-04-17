from tkinter import *

root = Tk()
root.title("PanedWindow Example")
root.geometry("400x200")

pw = PanedWindow(root, orient=HORIZONTAL)
pw.pack(fill=BOTH, expand=True)

left = Label(pw, text="Left Pane", bg="lightblue")
right = Label(pw, text="Right Pane", bg="lightgreen")

pw.add(left)
pw.add(right)

root.mainloop()