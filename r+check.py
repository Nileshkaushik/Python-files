from tkinter import *

root = Tk()
root.title("Common GUI Example")
root.geometry("350x300")

# -------- Radiobutton (Single Selection) --------
gender = IntVar()

Label(root, text="Select Gender:", font=("Arial", 12)).pack()

Radiobutton(root, text="Male", variable=gender, value=1).pack()
Radiobutton(root, text="Female", variable=gender, value=2).pack()

# -------- Checkbutton (Multiple Selection) --------
hobby1 = IntVar()
hobby2 = IntVar()

Label(root, text="Select Hobbies:", font=("Arial", 12)).pack()

Checkbutton(root, text="Reading", variable=hobby1).pack()
Checkbutton(root, text="Sports", variable=hobby2).pack()

# -------- Button to Show Result --------
def show():
    print("Gender:", gender.get())
    print("Reading:", hobby1.get())
    print("Sports:", hobby2.get())

Button(root, text="Submit", command=show).pack(pady=10)

root.mainloop()