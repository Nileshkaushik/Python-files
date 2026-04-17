from tkinter import *

def hello():
    print("Hello clicked")

root = Tk()
root.title("Menu Bar Example")

# Create Menu Bar
menubar = Menu(root)

# Create File Menu
filemenu = Menu(menubar, tearoff=0)
filemenu.add_command(label="Open", command=hello)
filemenu.add_command(label="Save", command=hello)
filemenu.add_separator()
filemenu.add_command(label="Exit", command=root.quit)

# Add File Menu to Menu Bar
menubar.add_cascade(label="File", menu=filemenu)

# Display Menu Bar
root.config(menu=menubar)

root.mainloop()