from tkinter import *

root = Tk()
root.title("Menu Bar Example")

# Create Menu Bar
menubar = Menu(root)

# Create File Menu
file_menu = Menu(menubar, tearoff=1)
file_menu.add command(label="New")
file_menu.add_command(label="Open")
file_menu.add_command(label="Exit", command=root.quit)

# Add File menu to menubar
menubar.add_cascade(label="File", menu=file_menu)

# Display the menubar
root.config(menu=menubar)

root.mainloop()