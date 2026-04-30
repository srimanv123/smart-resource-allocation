import tkinter as tk
from tkinter import messagebox

# Store tasks
tasks = []

# Add task
def add_task():
    try:
        start = int(start_entry.get())
        end = int(end_entry.get())

        if start >= end:
            messagebox.showerror("Error", "Start time must be less than end time")
            return

        tasks.append((start, end))
        listbox.insert(tk.END, f"Task {len(tasks)}: ({start}, {end})")

        start_entry.delete(0, tk.END)
        end_entry.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Please enter valid numbers")

# Run greedy algorithm
def schedule_tasks():
    if not tasks:
        messagebox.showinfo("Info", "No tasks added")
        return

    # Sort by end time
    sorted_tasks = sorted(tasks, key=lambda x: x[1])

    selected = []
    last_end = -1

    for task in sorted_tasks:
        if task[0] >= last_end:
            selected.append(task)
            last_end = task[1]

    # Display result
    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, "Selected Tasks:\n")

    for i, t in enumerate(selected):
        result_text.insert(tk.END, f"Task {i+1}: ({t[0]}, {t[1]})\n")

    result_text.insert(tk.END, f"\nTotal Tasks Selected: {len(selected)}")

# Clear all
def clear_tasks():
    tasks.clear()
    listbox.delete(0, tk.END)
    result_text.delete("1.0", tk.END)

# GUI window
root = tk.Tk()
root.title("Optimal Task Scheduler (Greedy)")
root.geometry("500x500")

# Input fields
tk.Label(root, text="Start Time").pack()
start_entry = tk.Entry(root)
start_entry.pack()

tk.Label(root, text="End Time").pack()
end_entry = tk.Entry(root)
end_entry.pack()

# Buttons
tk.Button(root, text="Add Task", command=add_task).pack(pady=5)
tk.Button(root, text="Schedule Tasks", command=schedule_tasks).pack(pady=5)
tk.Button(root, text="Clear", command=clear_tasks).pack(pady=5)

# Task list
tk.Label(root, text="Tasks List").pack()
listbox = tk.Listbox(root, width=50)
listbox.pack()

# Result box
tk.Label(root, text="Result").pack()
result_text = tk.Text(root, height=10, width=50)
result_text.pack()

# Run app
root.mainloop()