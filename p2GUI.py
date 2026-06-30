import tkinter as tk
from tkinter import messagebox


class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def insert(self, item, position):
        if position < 0 or position > len(self.items):
            raise Exception("Invalid Position!")
        self.items.insert(position, item)

    def delete(self, position):
        if self.is_empty():
            raise Exception("Stack is Empty!")
        if position < 0 or position >= len(self.items):
            raise Exception("Invalid Position!")
        return self.items.pop(position)

    def peek(self):
        if self.is_empty():
            raise Exception("Stack is Empty!")
        return self.items[-1]

    def size(self):
        return len(self.items)

    def traverse(self):
        if self.is_empty():
            return "Stack is Empty!"
        return " <- ".join(self.items)


stack = Stack()


def update_display():
    display.delete(1.0, tk.END)

    if stack.is_empty():
        display.insert(tk.END, "Stack is Empty!")
    else:
        for item in reversed(stack.items):
            display.insert(tk.END, "| " + item + " |\n")
        display.insert(tk.END, "------")


def insert_item():
    try:
        item = item_entry.get()
        pos = int(position_entry.get())

        stack.insert(item, pos)
        update_display()

        messagebox.showinfo("Success", "Item Inserted Successfully")

        item_entry.delete(0, tk.END)
        position_entry.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def delete_item():
    try:
        pos = int(position_entry.get())
        item = stack.delete(pos)

        update_display()

        messagebox.showinfo("Deleted", item + " Deleted Successfully")

        position_entry.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def peek_item():
    try:
        messagebox.showinfo("Top Item", stack.peek())
    except Exception as e:
        messagebox.showerror("Error", str(e))


def check_empty():
    if stack.is_empty():
        messagebox.showinfo("Status", "Stack is Empty")
    else:
        messagebox.showinfo("Status", "Stack is Not Empty")


def stack_size():
    messagebox.showinfo("Size", str(stack.size()))


def traverse_stack():
    messagebox.showinfo("Traverse", stack.traverse())


root = tk.Tk()
root.title("Stack Operations")
root.geometry("650x500")
root.configure(bg="#DDEEFF")

title = tk.Label(root,
                 text="STACK OPERATIONS",
                 font=("Arial", 20, "bold"),
                 bg="#DDEEFF",
                 fg="navy")
title.pack(pady=10)

frame = tk.Frame(root, bg="#DDEEFF")
frame.pack()

tk.Label(frame,
         text="Item",
         bg="#DDEEFF",
         font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=5)

item_entry = tk.Entry(frame, width=20)
item_entry.grid(row=0, column=1)

tk.Label(frame,
         text="Position",
         bg="#DDEEFF",
         font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=5)

position_entry = tk.Entry(frame, width=20)
position_entry.grid(row=1, column=1)

button_frame = tk.Frame(root, bg="#DDEEFF")
button_frame.pack(pady=15)

tk.Button(button_frame,
          text="Insert",
          width=12,
          bg="green",
          fg="white",
          command=insert_item).grid(row=0, column=0, padx=5, pady=5)

tk.Button(button_frame,
          text="Delete",
          width=12,
          bg="red",
          fg="white",
          command=delete_item).grid(row=0, column=1, padx=5, pady=5)

tk.Button(button_frame,
          text="Peek",
          width=12,
          bg="blue",
          fg="white",
          command=peek_item).grid(row=0, column=2, padx=5, pady=5)

tk.Button(button_frame,
          text="Is Empty",
          width=12,
          bg="orange",
          command=check_empty).grid(row=1, column=0, padx=5, pady=5)

tk.Button(button_frame,
          text="Size",
          width=12,
          bg="purple",
          fg="white",
          command=stack_size).grid(row=1, column=1, padx=5, pady=5)

tk.Button(button_frame,
          text="Traverse",
          width=12,
          bg="teal",
          fg="white",
          command=traverse_stack).grid(row=1, column=2, padx=5, pady=5)

tk.Button(root,
          text="Exit",
          width=15,
          bg="black",
          fg="white",
          command=root.destroy).pack(pady=10)

tk.Label(root,
         text="Current Stack",
         font=("Arial", 15, "bold"),
         bg="#DDEEFF").pack()

display = tk.Text(root,
                  width=20,
                  height=10,
                  font=("Consolas", 14))
display.pack(pady=10)

update_display()

root.mainloop()
