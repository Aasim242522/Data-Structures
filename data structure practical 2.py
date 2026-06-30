import os
import time
from termcolor import colored, cprint

class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def insert(self, item, position):
        if position < 0 or position > len(self.items):
            raise IndexError("Invalid position")
        self.items.insert(position, item)
        print(colored(f"'{item}' has been inserted at position {position}.", "green"))
        self.animate_insert(item)

    def delete(self, position):
        if position < 0 or position >= len(self.items):
            raise IndexError("Invalid position")
        item = self.items.pop(position)
        print(colored(f"'{item}' has been deleted from position {position}.", "red"))
        self.animate_delete(item)
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from an empty stack")
        return self.items[-1]

    def size(self):
        return len(self.items)

    def traverse(self):
        if self.is_empty():
            raise IndexError("Cannot traverse an empty stack")
        return " <- ".join(self.items)

    def __str__(self):
        return " <- ".join(reversed(self.items)) if self.items else "Stack is empty"

    def animate_insert(self, item):
        for _ in range(3):
            print(colored(f"Inserting {item}...", "yellow"))
            time.sleep(0.3)
        self.clear_screen()

    def animate_delete(self, item):
        for _ in range(3):
            print(colored(f"Deleting {item}...", "magenta"))
            time.sleep(0.3)
        self.clear_screen()

    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

def stack_operations():
    stack = Stack()
    cprint("Welcome to the Interactive Stack Operations Program!", "cyan", attrs=["bold"])
    
    while True:
        print("\nCurrent Stack: ", colored(str(stack), "blue"))
        print(colored("1. Insert an item", "yellow"))
        print(colored("2. Delete an item", "yellow"))
        print(colored("3. Peek at the top item", "yellow"))
        print(colored("4. Check if the stack is empty", "yellow"))
        print(colored("5. Get the size of the stack", "yellow"))
        print(colored("6. Traverse the stack", "yellow"))
        print(colored("7. Quit", "yellow"))
        
        try:
            choice = int(input(colored("Choose an operation (1-7): ", "green")))
        except ValueError:
            cprint("Invalid input. Please enter a number.", "red")
            continue

        if choice == 1:
            item = input(colored("Enter an item to insert: ", "green"))
            pos = int(input(colored("Enter position: ", "green")))
            stack.insert(item, pos)
        elif choice == 2:
            pos = int(input(colored("Enter position to delete: ", "green")))
            stack.delete(pos)
        elif choice == 3:
            print(f"Top: {stack.peek()}")
        elif choice == 7:
            break

if __name__ == "__main__":
    stack_operations()

import tkinter as tk
from tkinter import messagebox

# Assuming your Stack class is already defined above this...

class StackGUI:
    def __init__(self, root):
        self.stack = Stack()
        self.root = root
        self.root.title("Stack ADT GUI")

        # Input field
        self.entry = tk.Entry(root)
        self.entry.pack(pady=5)

        # Buttons
        tk.Button(root, text="Push (Insert)", command=self.push_item).pack()
        tk.Button(root, text="Pop (Delete)", command=self.pop_item).pack()
        tk.Button(root, text="Peek", command=self.peek_item).pack()

        # Display Label
        self.label = tk.Label(root, text="Stack: Empty")
        self.label.pack(pady=10)

    def update_label(self):
        self.label.config(text=f"Stack: {str(self.stack)}")

    def push_item(self):
        item = self.entry.get()
        if item:
            self.stack.insert(item, len(self.stack.items)) # Inserts at end
            self.update_label()
            self.entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter an item")

    def pop_item(self):
        try:
            self.stack.delete(len(self.stack.items) - 1)
            self.update_label()
        except IndexError:
            messagebox.showerror("Error", "Stack is empty!")

    def peek_item(self):
        try:
            messagebox.showinfo("Peek", f"Top item: {self.stack.peek()}")
        except IndexError:
            messagebox.showerror("Error", "Stack is empty!")

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = StackGUI(root)
    root.mainloop()
