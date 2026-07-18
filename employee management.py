from tkinter import *
from tkinter import messagebox
from datetime import datetime

root = Tk()
root.title("Employee Management System | Gazala")
root.geometry("900x550")
root.resizable(False, False)
root.config(bg="#d9f2ff")
title = Label(root, text="EMPLOYEE MANAGEMENT SYSTEM  | Gazala", font=("Arial", 20, "bold"), bg="#004080", fg="white", pady=10)
title.pack(fill=X)
data_label = Label(root, text=datetime.now().strftime("%d-%m-%Y"), font=("Arial", 10, "bold"), bg="#d9f2ff")
data_label.pack()

frame = Frame(root, bg="white", bd=3, relief=RIDGE)
frame.place(x=30, y=70, width=350, height=430)

Label(frame, text="Employee Id", font=("Arial", 12, "bold"), bg="white").place(x=20, y=30)
id_entry = Entry(frame, font=("Arial", 12), width=22)
id_entry.place(x=140, y=30)

Label(frame, text="Name", font=("Arial", 12, "bold"), bg="white").place(x=20, y=80)
name_entry = Entry(frame, font=("Arial", 12), width=22)
name_entry.place(x=140, y=80)

Label(frame, text="Department", font=("Arial", 12, "bold"), bg="white").place(x=20, y=130)
dept_entry = Entry(frame, font=("Arial", 12), width=22)
dept_entry.place(x=140, y=130)

Label(frame, text="Salary", font=("Arial", 12, "bold"), bg="white").place(x=20, y=180)
salary_entry = Entry(frame, font=("Arial", 12), width=22)
salary_entry.place(x=140, y=180)

Label(frame, text="Contact", font=("Arial", 12, "bold"), bg="white").place(x=20, y=230)
contact_entry = Entry(frame, font=("Arial", 12), width=22)
contact_entry.place(x=140, y=230)

def save_data():
    if id_entry.get() == "" or name_entry.get() == "" or dept_entry.get() == "" or salary_entry.get() == "" or contact_entry.get() == "":
        messagebox.showerror("Error", "All Fields Are Required")
        return
    record = f"{id_entry.get()} | {name_entry.get()} | {dept_entry.get()} | {salary_entry.get()} | {contact_entry.get()}"
    file = open("employee.txt", "a", encoding="utf-8")
    file.write(record + "\n")
    file.close()
    listbox.insert(END, record)
    update_count()
    messagebox.showinfo("Success", "Employee Saved Successfully")
    clear_data()
    
def search_data():
    search_id = id_entry.get()

    listbox.delete(0, END)

    found = False

    try:
        file = open("employee.txt", "r", encoding="utf-8")

        for line in file:
            if line.startswith(search_id + " |"):
                listbox.insert(END, line.strip())
                found = True

        file.close()

        if not found:
            messagebox.showinfo("Search", "Employee Not Found")

    except FileNotFoundError:
        messagebox.showerror("Error", "No record found")
        
def delete_data():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Please Select a Record")
        return
    listbox.delete(selected)
    update_count()
    messagebox.showinfo("Success", "Record Deleted")  

def clear_data():
    id_entry.delete(0, END)
    name_entry.delete(0, END)
    dept_entry.delete(0, END)
    salary_entry.delete(0, END)
    contact_entry.delete(0, END) 
    listbox.selection_clear(0, END)   

def update_data():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Please Select a Record")
        return
    record = f"{id_entry.get()} | {name_entry.get()} | {dept_entry.get()} | Rs.{salary_entry.get()} | {contact_entry.get()} " 
    listbox.delete(selected)
    listbox.insert(selected, record)
    messagebox.showinfo("Success", "Record Updated Successfully")     
    clear_data()
     
def load_data():
    listbox.delete(0, END)
    try:
        file = open("employee.txt", "r", encoding="utf-8")
        for line in file:
            listbox.insert(END, line.strip())
        file.close()
    except FileNotFoundError:
        pass    

def update_count():
    total_label.config(text=f"Total Employees : {listbox.size()}")
    
def select_record(event):
    selected = listbox.curselection()
    if not selected:
        return 
    record = listbox.get(selected[0])
    data = record.split(" | ")
    id_entry.delete(0, END)
    name_entry.delete(0, END)
    dept_entry.delete(0, END)
    salary_entry.delete(0, END)
    contact_entry.delete(0, END)
    id_entry.insert(0, data[0])
    name_entry.insert(0, data[1])
    dept_entry.insert(0, data[2])
    salary = data[3].replace("₹", "")
    salary_entry.insert(0, salary)
    contact_entry.insert(0, data[4])

def exit_app():
    result = messagebox.askyesno("Exit", "Do you want to exit the application?")
    if result:
        root.destroy()
Button(frame, text="Save", width=10, bg="green", fg="white", command=save_data).place(x=20, y=320)

Button(frame, text="Search", width=10, bg="blue", fg="white", command=search_data).place(x=130, y=320)

Button(frame, text="Update", width=10, bg="orange", fg="white", command=update_data).place(x=240, y=320)

Button(frame, text="Delete", width=10, bg="red", fg="white", command=delete_data).place(x=75, y=370)

Button(frame, text="Clear", width=10, bg="gray", fg="white", command=clear_data).place(x=190, y=370)

Button(frame, text="Exit", width=10, bg="black", fg="white", command=exit_app).place(x=300, y=370)

list_frame = Frame(root, bg="white", bd=3, relief=RIDGE)
list_frame.place(x=420, y=70, width=350, height=430)

Label(list_frame, text="Employee Records", font=("Arial", 14, "bold"), bg="#004080", fg="white").pack(fill=X)
scroll = Scrollbar(list_frame)
scroll.pack(side=RIGHT, fill=Y)

listbox = Listbox(list_frame, font=("Arial", 11), yscrollcommand=scroll.set)
listbox.pack(fill=BOTH, expand=True)

scroll.config(command=listbox.yview)
total_label = Label(list_frame, text="Total Employees : 0", font=("Arial", 12, "bold"), bg="white", fg="blue")
total_label.pack(pady=10)
listbox.bind("<<ListboxSelect>>", select_record)

load_data()
update_count()

footer = Label(root, text="Developed by Gazala", font=("Arial", 10), bg="#004080", fg="white")
footer.pack(side=BOTTOM, fill=X)
root.mainloop()
