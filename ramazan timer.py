import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def start_countdown():
    try:
        global target_datetime

        date_str = date_entry.get()
        time_str = time_entry.get()

        if date_str == "" or time_str == "":
            messagebox.showerror("Error", "Please enter both date and time!")
            return

        target_datetime = datetime.strptime(date_str + " " + time_str, "%Y-%m-%d %H:%M:%S")

        if target_datetime <= datetime.now():
            messagebox.showerror("Error", "Target date/time must be in the future!")
            return

        update_countdown()

    except ValueError:
        messagebox.showerror("Error", "Invalid format!\nUse YYYY-MM-DD and HH:MM:SS")

def update_countdown():
    remaining = target_datetime - datetime.now()

    if remaining.total_seconds() > 0:
        days = remaining.days
        seconds = remaining.seconds

        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        seconds = seconds % 60

        result_label.config(
            text=f"{days} Days\n{hours:02d} Hours\n{minutes:02d} Minutes\n{seconds:02d} Seconds"
        )

        root.after(1000, update_countdown)
    else:
        result_label.config(text="⏰ Time's Up!")

# Main Window
root = tk.Tk()
root.title("Countdown Timer")
root.geometry("400x400")
root.config(bg="#1e1e2f")

# Title
tk.Label(root, text="Countdown Timer", font=("Arial", 18, "bold"),
         bg="#1e1e2f", fg="white").pack(pady=15)

# Date Input
tk.Label(root, text="Enter Date (YYYY-MM-DD)", bg="#1e1e2f",
         fg="white").pack()
date_entry = tk.Entry(root, width=20, font=("Arial", 12))
date_entry.pack(pady=5)

# Time Input
tk.Label(root, text="Enter Time (HH:MM:SS)", bg="#1e1e2f",
         fg="white").pack()
time_entry = tk.Entry(root, width=20, font=("Arial", 12))
time_entry.pack(pady=5)

# Start Button
tk.Button(root, text="Start Countdown", command=start_countdown,
          bg="#ff9800", fg="white", font=("Arial", 12, "bold")).pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 16, "bold"),
                        bg="#1e1e2f", fg="#00ffcc")
result_label.pack(pady=20)

root.mainloop()
