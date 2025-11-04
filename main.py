import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get()
    if task:
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def delete_task():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
    except:
        messagebox.showwarning("Warning", "No task selected!")

def clear_all():
    listbox.delete(0, tk.END)

def save_tasks():
    with open("tasks.txt", "w") as f:
        for task in listbox.get(0, tk.END):
            f.write(task + "\n")
    messagebox.showinfo("Saved", "Tasks saved to tasks.txt")

root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x400")

entry = tk.Entry(root, width=40)
entry.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Add Task", command=add_task).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Delete Task", command=delete_task).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Clear All", command=clear_all).grid(row=0, column=2, padx=5)
tk.Button(frame, text="Save Tasks", command=save_tasks).grid(row=0, column=3, padx=5)

listbox = tk.Listbox(root, width=50, height=15)
listbox.pack(pady=10)

root.mainloop()