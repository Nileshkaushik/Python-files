from tkinter import *

# Create main window
root = Tk()
root.title("Spinbox Example")

# Create Spinbox widget
spin = Spinbox(root, from_=0, to=10)
spin.pack()

# Run the application
root.mainloop()