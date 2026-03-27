import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("Listbox with Scrollbar Example")
root.geometry("400x300")
frame = tk.Frame(root)
frame.pack(pady=20)
scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
listbox = tk.Listbox(frame, width=30, height=10, yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)
listbox.pack(side=tk.LEFT)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
for i in range(1, 31):
    listbox.insert(tk.END, f"Item {i}")
entry = tk.Entry(root)
entry.pack(pady=5)
def add_item():
    item = entry.get()
    if item:
        listbox.insert(tk.END, item)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Enter an item")
def delete_item():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
    except IndexError:
        messagebox.showwarning("Warning", "Select an item to delete")
def show_item():
    try:
        selected = listbox.get(listbox.curselection())
        messagebox.showinfo("Selected Item", selected)
    except:
        messagebox.showwarning("Warning", "Select an item")
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)
tk.Button(btn_frame, text="Add", width=10, command=add_item).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Delete", width=10, command=delete_item).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Show", width=10, command=show_item).grid(row=0, column=2, padx=5)
root.mainloop()

