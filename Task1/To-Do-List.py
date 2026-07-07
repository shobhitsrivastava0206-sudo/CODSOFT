import tkinter as tk
from tkinter import messagebox
import json, os

FILE = "tasks.json"

# Data
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return []

def save():
    with open(FILE, "w") as f:
        json.dump(tasks, f)

def get_selected():
    index = listbox.curselection()
    if not index:
        messagebox.showwarning("No Selection", "Please select a task.")
        return None
    visible = [
        t for t in tasks
        if not (filter_var.get() == "Pending"   and     t["done"])
        and not (filter_var.get() == "Completed" and not t["done"])
    ]
    return visible[index[0]]

def add_task():
    name = entry.get().strip()
    if not name:
        messagebox.showwarning("Empty", "Please enter a task name.")
        return
    tasks.append({"name": name, "done": False})
    save()
    entry.delete(0, tk.END)
    refresh()

def complete_task():
    task = get_selected()
    if not task:
        return
    if task["done"]:
        messagebox.showinfo("Already Done", "This task is already completed.")
        return
    task["done"] = True
    save()
    refresh()

def delete_task():
    task = get_selected()
    if task:
        tasks.remove(task)
        save()
        refresh()

def refresh():
    listbox.delete(0, tk.END)

    for task in tasks:
        # Skip tasks that don't match current filter
        if filter_var.get() == "Pending"   and     task["done"]: continue
        if filter_var.get() == "Completed" and not task["done"]: continue

        # Build row text and color based on status
        if task["done"]:
            label = f"  [Completed]  {task['name']}"
            color = "white"   
        else:
            label = f"  [Pending]    {task['name']}"
            color = "white"   

        listbox.insert(tk.END, label)
        listbox.itemconfig(tk.END, background=color)

    # Update stats bar
    total     = len(tasks)
    pending   = sum(1 for t in tasks if not t["done"])
    completed = sum(1 for t in tasks if     t["done"])
    stats.config(text=f"Total: {total}    Pending: {pending}    Completed: {completed}")

tasks = load_tasks()

root = tk.Tk()
root.title("To-Do List")
root.geometry("480x560")
root.resizable(False, False)
root.configure(bg="white")

# Title
tk.Label(root, text="To-Do List", bg="white",fg="blue",font=(100)).pack(pady=(20, 4))
tk.Label(root, text="Stay organized. Get things done.", bg="white", fg="grey").pack()
tk.Frame(root, height=1, bg="white").pack(fill="x", padx=20, pady=12)

# Input
tk.Label(root, text="New Task", font=("Arial", 10, "bold"), bg="white", fg="dark grey").pack(anchor="w", padx=25, pady=(0, 3))
input_frame = tk.Frame(root, bg="white")
input_frame.pack(padx=20, fill="x")
entry = tk.Entry(input_frame, font=("Arial", 12), bd=1, relief="solid")
entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
entry.bind("<Return>", lambda e: add_task())
tk.Button(input_frame, text="Add", font=("Arial", 11, "bold"), bg="blue", fg="white", relief="flat", padx=14, pady=6, cursor="hand2", command=add_task).pack(side="left")

# Filter
filter_frame = tk.Frame(root, bg="white")
filter_frame.pack(padx=20, fill="x", pady=12)
tk.Label(filter_frame, text="Show:", font=("Arial", 10, "bold"), bg="white", fg="grey").pack(side="left", padx=(5, 8))
filter_var = tk.StringVar(value="All")
for opt in ["All", "Pending", "Completed"]:
    tk.Radiobutton(filter_frame, text=opt, variable=filter_var, value=opt, font=("Arial", 10), bg="white", cursor="hand2", command=refresh).pack(side="left", padx=6)

# Task list
tk.Label(root, text="Tasks", font=("Arial", 10, "bold"), bg="white", fg="grey").pack(anchor="w", padx=25, pady=(0, 3))
listbox = tk.Listbox(root, font=("Arial", 11), bd=1, relief="solid", selectbackground="dark grey", selectforeground="white", activestyle="none", height=10)
listbox.pack(padx=20, fill="x")

# Buttons
btn_frame = tk.Frame(root, bg="white")
btn_frame.pack(pady=12)
tk.Button(btn_frame, text="Mark as Completed", font=("Arial", 11), bg="green", fg="white", relief="flat", padx=14, pady=7, cursor="hand2", command=complete_task).pack(side="left", padx=8)
tk.Button(btn_frame, text="Delete Task",font=("Arial", 11), bg="red", fg="white", relief="flat", padx=14, pady=7, cursor="hand2", command=delete_task).pack(side="left",  padx=8)

# Stats bar
tk.Frame(root, height=1, bg="white").pack(fill="x", padx=20)
stats = tk.Label(root, text="", font=("Arial", 10), bg="white", fg="grey")
stats.pack(pady=8)

# Start
refresh()
root.mainloop()
