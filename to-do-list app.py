# ==========================================================
# Center Project
# Title: Smart To-Do List Manager
# Language: Python
# GUI Library: Tkinter
# Features: File Saving, Priority, Date-Time, Status Bar
# ==========================================================

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import datetime
import os


class ToDoApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Smart To-Do List Manager")
        self.root.geometry("600x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#ecf0f1")

        # ---------- Title ----------
        title = tk.Label(
            root,
            text="SMART TO-DO LIST MANAGER",
            font=("Helvetica", 20, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=15
        )
        title.pack(fill="x")

        # ---------- Date & Time ----------
        self.time_label = tk.Label(root, font=("Helvetica", 10), bg="#ecf0f1")
        self.time_label.pack(pady=5)
        self.update_time()

        # ---------- Input Frame ----------
        input_frame = tk.Frame(root, bg="#ecf0f1")
        input_frame.pack(pady=15)

        self.task_entry = tk.Entry(input_frame, width=25, font=("Helvetica", 12))
        self.task_entry.grid(row=0, column=0, padx=5)

        self.priority = ttk.Combobox(
            input_frame,
            values=["High", "Medium", "Low"],
            width=10
        )
        self.priority.grid(row=0, column=1, padx=5)
        self.priority.set("Medium")

        add_btn = tk.Button(
            input_frame,
            text="Add Task",
            bg="#27ae60",
            fg="white",
            command=self.add_task
        )
        add_btn.grid(row=0, column=2, padx=5)

        # ---------- List Section ----------
        list_frame = tk.Frame(root)
        list_frame.pack()

        self.task_listbox = tk.Listbox(
            list_frame,
            width=60,
            height=15,
            font=("Helvetica", 11),
            selectbackground="#3498db"
        )
        self.task_listbox.pack(side="left")

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.task_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.task_listbox.yview)

        # ---------- Button Section ----------
        button_frame = tk.Frame(root, bg="#ecf0f1")
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="Mark Completed",
                  bg="#8e44ad", fg="white",
                  command=self.mark_completed).grid(row=0, column=0, padx=5)

        tk.Button(button_frame, text="Delete Selected",
                  bg="#e74c3c", fg="white",
                  command=self.delete_task).grid(row=0, column=1, padx=5)

        tk.Button(button_frame, text="Clear All",
                  bg="#34495e", fg="white",
                  command=self.clear_tasks).grid(row=0, column=2, padx=5)

        # ---------- Status Bar ----------
        self.status = tk.Label(
            root,
            text="Welcome to Smart To-Do List Manager",
            bd=1,
            relief=tk.SUNKEN,
            anchor="w"
        )
        self.status.pack(side="bottom", fill="x")

        # Load tasks if file exists
        self.load_tasks()

    # ---------- Date & Time ----------
    def update_time(self):
        now = datetime.datetime.now().strftime("%A, %d %B %Y  |  %H:%M:%S")
        self.time_label.config(text=now)
        self.root.after(1000, self.update_time)

    # ---------- Add Task ----------
    def add_task(self):
        task = self.task_entry.get().strip()
        priority = self.priority.get()

        if task:
            task_text = f"[{priority}] {task}"
            self.task_listbox.insert(tk.END, task_text)
            self.task_entry.delete(0, tk.END)
            self.save_tasks()
            self.status.config(text="Task added successfully.")
        else:
            messagebox.showwarning("Input Error", "Please enter a task!")

    # ---------- Mark Completed ----------
    def mark_completed(self):
        try:
            selected = self.task_listbox.curselection()
            task = self.task_listbox.get(selected)
            self.task_listbox.delete(selected)
            self.task_listbox.insert(selected, "✔ " + task)
            self.save_tasks()
            self.status.config(text="Task marked as completed.")
        except:
            messagebox.showwarning("Selection Error", "Select a task first!")

    # ---------- Delete Task ----------
    def delete_task(self):
        try:
            selected = self.task_listbox.curselection()
            self.task_listbox.delete(selected)
            self.save_tasks()
            self.status.config(text="Task deleted.")
        except:
            messagebox.showwarning("Selection Error", "Select a task to delete!")

    # ---------- Clear All ----------
    def clear_tasks(self):
        if messagebox.askyesno("Confirm", "Delete all tasks?"):
            self.task_listbox.delete(0, tk.END)
            self.save_tasks()
            self.status.config(text="All tasks cleared.")

    # ---------- Save Tasks to File ----------
    def save_tasks(self):
        with open("tasks.txt", "w") as file:
            tasks = self.task_listbox.get(0, tk.END)
            for task in tasks:
                file.write(task + "\n")

    # ---------- Load Tasks ----------
    def load_tasks(self):
        if os.path.exists("tasks.txt"):
            with open("tasks.txt", "r") as file:
                for line in file:
                    self.task_listbox.insert(tk.END, line.strip())


# ---------- Run App ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
