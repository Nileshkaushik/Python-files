from tkinter import *
from tkinter import ttk

# Create main window
root = Tk()
root.title("CGC ERP Portal")
root.geometry("500x450")

# Title
Label(root, text="CGC ERP SYSTEM", font=("Arial", 20, "bold")).pack(pady=15)

# Frame for login
frame = Frame(root)
frame.pack(pady=10)

# Username
Label(frame, text="Username").grid(row=0, column=0, padx=10, pady=5)
entry_user = Entry(frame)
entry_user.grid(row=0, column=1)

# Password
Label(frame, text="Password").grid(row=1, column=0, padx=10, pady=5)
entry_pass = Entry(frame, show="*")
entry_pass.grid(row=1, column=1)

# Role selection (Spinbox)
Label(frame, text="Role").grid(row=2, column=0, padx=10, pady=5)
spin = Spinbox(frame, values=("Student", "Faculty", "Admin"))
spin.grid(row=2, column=1)

# Progress Bar
progress = ttk.Progressbar(root, length=300, mode="determinate")
progress.pack(pady=20)

# Function for login
def login():
    progress['value'] = 0
    for i in range(101):
        progress['value'] = i
        root.update_idletasks()

    print("Username:", entry_user.get())
    print("Password:", entry_pass.get())
    print("Role:", spin.get())

# Login Button
Button(root, text="Login", width=20, command=login).pack(pady=10)

# Footer
Label(root, text="© CGC College", font=("Arial", 10)).pack(side=BOTTOM, pady=10)

# Run window
root.mainloop()