import tkinter as tk
from tkinter import messagebox

# Function to calculate BMI
def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        
        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)
        
        # Determine BMI category
        if bmi < 18.5:
            category = "Underweight"
        elif bmi >= 18.5 and bmi < 24.9:
            category = "Normal"
        elif bmi >= 25 and bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"
        
        result_label.config(text=f"BMI: {bmi}\nCategory: {category}")
        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers!")

# Create main window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("300x300")

# Weight label and entry
tk.Label(root, text="Enter Weight (kg):").pack(pady=5)
weight_entry = tk.Entry(root)
weight_entry.pack(pady=5)

# Height label and entry
tk.Label(root, text="Enter Height (meters):").pack(pady=5)
height_entry = tk.Entry(root)
height_entry.pack(pady=5)

# Calculate button
tk.Button(root, text="Calculate BMI", command=calculate_bmi).pack(pady=10)

# Result label
result_label = tk.Label(root, text="")
result_label.pack(pady=10)

# Run application
root.mainloop()
