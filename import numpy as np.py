import numpy as np
import matplotlib.pyplot as plt

# Students and their marks
students = ["Amit", "Riya", "Karan"]
marks = np.array([80, 75, 90])  # Marks in 1 subject

# Calculate average
average = np.mean(marks)

print("Student Marks:", marks)
print("Class Average:", average)

# Plot
plt.bar(students, marks)
plt.axhline(y=average, color='r', linestyle='--', label=f'Average = {average:.1f}')
plt.title("Student Marks with Average")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.show()
