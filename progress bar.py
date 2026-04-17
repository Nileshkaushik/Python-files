from tkinter import *
from tkinter import ttk

# Create window
root = Tk()
root.title("Simple Progress Bar")

# Create progress bar
bar = ttk.Progressbar(root, length=200)
bar.pack(pady=20)

# Function to fill progress bar
def start():
    bar['value'] = 100   # fill completely

# Button to start progress
btn = Button(root, text="Start", command=start)
btn.pack()

# Run window
root.mainloop()