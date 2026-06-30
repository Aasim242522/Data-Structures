class StudentADT:
    def __init__(self):
        self.students = {}  # Using a dictionary as our data structure

    def create(self, student_id, name):
        self.students[student_id] = name
        print(f"Student {name} created.")

    def update(self, student_id, new_name):
        if student_id in self.students:
            self.students[student_id] = new_name
            print(f"Student ID {student_id} updated.")
        else:
            print("Student not found.")

    def delete(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            print(f"Student ID {student_id} deleted.")
        else:
            print("Student not found.")

    def display(self):
        print("Current Records:", self.students)


def cli_interface():
    system = StudentADT()
    while True:
        choice = input("\n1: Create, 2: Update, 3: Delete, 4: Display, 5: Exit\nChoice: ")
        if choice == '1':
            sid = input("ID: "); name = input("Name: ")
            system.create(sid, name)
        elif choice == '4':
            system.display()
        elif choice == '5':
            break


import tkinter as tk
from tkinter import messagebox

def gui_interface():
    root = tk.Tk()
    system = StudentADT()

    def add_student():
        system.create(entry_id.get(), entry_name.get())
        messagebox.showinfo("Success", "Student Added")

    entry_id = tk.Entry(root); entry_id.pack()
    entry_name = tk.Entry(root); entry_name.pack()
    tk.Button(root, text="Create", command=add_student).pack()
    root.mainloop()





if __name__ == "__main__":
    
    #cli_interface()  # Uncomment this to run the Command Line version
    gui_interface()  # Uncomment this to run the GUI version
