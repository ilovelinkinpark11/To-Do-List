import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x400")

tasks_file = "tasks.txt"

# ---- define functions ----
def add_task():
    task = entry.get()
    if task.strip() == "":
        messagebox.showwarning("Warning", "Task cannot be empty.")
        return

    listbox.insert(tk.END, "○" + task)
    entry.delete(0, tk.END)


def delete_task():
    try:
        selected = listbox.curselection()
        listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "No task selected.")


def mark_complete():
    try:
        selected = listbox.curselection()
        task = listbox.get(selected)

        clean_task = task.lstrip("○●")


        if task.startswith("○"):
            listbox.delete(selected)
            listbox.insert(selected, "●" + clean_task)  # fill circle
        else:
            listbox.delete(selected)
            listbox.insert(selected, "○" + clean_task)  # unfill circle

    except:
        messagebox.showwarning("Warning", "Select a task first.")


def clear_all():
    confirm = messagebox.askyesno("Confirm", "Delete all tasks?")
    if confirm:
        listbox.delete(0, tk.END)



def save_tasks():
    tasks = listbox.get(0, tk.END)
    try:
        with open(tasks_file, "w", encoding="utf-8") as file:
            for task in tasks:
                file.write(task + "\n")
        messagebox.showinfo("Success", "Tasks saved successfully.")
    except:
        messagebox.showerror("Error", "Could not save tasks.")


def load_tasks():
    try:
        with open(tasks_file, "r", encoding="utf-8") as file:
            tasks = file.readlines()

        listbox.delete(0, tk.END)

        for task in tasks:
            listbox.insert(tk.END, task.strip())

        messagebox.showinfo("Success", "Tasks loaded successfully.")
    except FileNotFoundError:
        messagebox.showwarning("Warning", "No saved tasks found.")
    except:
        messagebox.showerror("Error", "Could not load tasks.")


def on_enter_key(event):
    add_task()


def count_tasks():
    total = listbox.size()
    messagebox.showinfo("Task Count", f"You have {total} tasks.")


def remove_completed():
    tasks = listbox.get(0, tk.END)
    listbox.delete(0, tk.END)

    for task in tasks:
        if not task.startswith("●"):
            listbox.insert(tk.END, task)


def exit_app():
    confirm = messagebox.askyesno("Exit", "Are you sure you want to quit?")
    if confirm:
        root.destroy()


# ---- title label ----
title_label = tk.Label(
    root,
    text = "My To-Do List",
    font = ("Arial", 18, "bold"),
    pady = 10
)
title_label.pack()

# ---- enter task (field) ----
entry_frame = tk.Frame(root)
entry_frame.pack(pady = 5)

entry = tk.Entry(entry_frame, width = 20, font = (12))
entry.pack(side = tk.LEFT, padx = 10)

add_btn = tk.Button(
    entry_frame,
    text = "Add task",
    width = 8,
    command = add_task
)
add_btn.pack(side = tk.LEFT, padx = 10)

entry.bind("<Return>", on_enter_key)

# ---- listbox & scroll bar ----
list_frame = tk.Frame(root)
list_frame.pack(pady = 5)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side = tk.RIGHT, fill = tk.Y)

listbox = tk.Listbox(
    list_frame,
    width = 30,
    height = 10,
    font = ("Arial", 12),
    yscrollcommand = scrollbar.set
)
listbox.pack()

scrollbar.config(command = listbox.yview)

# ---- button frame ----
button_frame = tk.Frame(root)
button_frame.pack(pady = 5)

delete_btn = tk.Button(
    button_frame,
    text = "Delete task",
    width = 10,
    command = delete_task
)
delete_btn.grid(row = 0, column = 0, padx = 5, pady = 5)

complete_btn = tk.Button(
    button_frame,
    text = "Mark as Complete",
    width = 15,
    command = mark_complete
)
complete_btn.grid(row = 0, column = 1, padx = 5, pady = 5)

clear_btn = tk.Button(
    button_frame,
    text = "Clear All",
    width = 8,
    command = clear_all
)
clear_btn.grid(row = 0, column = 2, padx = 5, pady = 5)

# ---- save/load, count, exit frame ----
file_frame = tk.Frame(root)
file_frame.pack(pady = 5)


save_btn = tk.Button( # save button
    file_frame,
    text = "Save Tasks",
    width = 10,
    command = save_tasks
)
save_btn.grid(row = 0, column = 0, padx = 5, pady = 5)

count_btn = tk.Button(
    file_frame,
    text = "Count Tasks",
    width = 15,
    command = count_tasks
)
count_btn.grid(row = 0, column = 1, padx = 5, pady = 5)


load_btn = tk.Button( # load button
    file_frame,
    text = "Load Tasks",
    width = 8,
    command = load_tasks
)
load_btn.grid(row = 0, column = 2, padx = 5, pady = 5)


exit_btn = tk.Button(
    file_frame,
    text="Exit",
    width=8,
    command = exit_app
)
exit_btn.grid(row=0, column=3, padx=5, pady=5)

# ---- main loop ----
root.mainloop()