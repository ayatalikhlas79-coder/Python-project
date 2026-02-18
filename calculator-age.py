import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        # Validate empty fields
        if day_entry.get() == "" or month_entry.get() == "" or year_entry.get() == "":
            messagebox.showerror("Error", "All fields are required!")
            return

        birth_date = date(year, month, day)
        today = date.today()

        if birth_date > today:
            messagebox.showerror("Error", "Birth date cannot be in the future!")
            return

        # Calculate age
        years = today.year - birth_date.year
        months = today.month - birth_date.month
        days = today.day - birth_date.day

        if days < 0:
            months -= 1
            days += 30

        if months < 0:
            years -= 1
            months += 12

        result_label.config(
            text=f"Age: {years} Years\n{months} Months\n{days} Days"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid date!")

# Main Window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("350x300")
root.config(bg="#f0f8ff")

# Title
tk.Label(root, text="Age Calculator", font=("Arial", 16, "bold"), bg="#f0f8ff").pack(pady=10)

# Input Fields
frame = tk.Frame(root, bg="#f0f8ff")
frame.pack(pady=10)

tk.Label(frame, text="Day", bg="#f0f8ff").grid(row=0, column=0, padx=5)
day_entry = tk.Entry(frame, width=5)
day_entry.grid(row=1, column=0, padx=5)

tk.Label(frame, text="Month", bg="#f0f8ff").grid(row=0, column=1, padx=5)
month_entry = tk.Entry(frame, width=5)
month_entry.grid(row=1, column=1, padx=5)

tk.Label(frame, text="Year", bg="#f0f8ff").grid(row=0, column=2, padx=5)
year_entry = tk.Entry(frame, width=8)
year_entry.grid(row=1, column=2, padx=5)

# Button
tk.Button(root, text="Calculate Age", command=calculate_age, bg="#4CAF50", fg="white").pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f8ff")
result_label.pack(pady=10)

root.mainloop()
