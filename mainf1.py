import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import pymysql

win = tk.Tk()
win.geometry("1350x700+0+0")
win.title("Student Management System")


title_label = tk.Label(win, text="Student Management System", font=("Arial", 30, "bold"),border = 12,relief=tk.RIDGE, bg="lightgrey")
title_label.pack(side=tk.TOP, fill=tk.X)

detail_frame = tk.LabelFrame(win,text="Enter Details",font=("Arial", 20,), bd=12, relief=tk.RIDGE, bg="lightgrey")
detail_frame.place(x=20, y=90, width=420, height=575)

data_frame = tk.Frame(win, bd=12, bg="lightgrey", relief=tk.RIDGE)
data_frame.place(x=475, y=90, width=810, height=575)

#=========================#
#variables

rollno = tk.StringVar()
name = tk.StringVar()
father = tk.StringVar()
class_ = tk.StringVar()
section = tk.StringVar()
contact = tk.StringVar()
address = tk.StringVar()
gender = tk.StringVar()
dob = tk.StringVar()


search_by = tk.StringVar()
# ======Entry Frame======
roll_label = tk.Label(detail_frame, text="Roll No", font=("Arial", 17), bg="lightgrey")
roll_label.grid(row=0, column=0, padx=2, pady=2)
roll_entry = tk.Entry(detail_frame, font=("Arial", 17), bd=7, textvariable=rollno)
roll_entry.grid(row=0, column=1, padx=2, pady=2)

name_label = tk.Label(detail_frame, text="Name", font=("Arial", 17), bg="lightgrey")
name_label.grid(row=1, column=0, padx=2, pady=2)
name_entry = tk.Entry(detail_frame, font=("Arial", 17), bd=7, textvariable=name)
name_entry.grid(row=1, column=1, padx=2, pady=2)

class_label = tk.Label(detail_frame, text="Class", font=("Arial", 17), bg="lightgrey")
class_label.grid(row=2, column=0, padx=2, pady=2)
class_entry = tk.Entry(detail_frame, font=("Arial", 17), bd=7, textvariable=class_)
class_entry.grid(row=2, column=1, padx=2, pady=2)

section_label = tk.Label(detail_frame, text="Section", font=("Arial", 17), bg="lightgrey")
section_label.grid(row=3, column=0, padx=2, pady=2)
section_entry = tk.Entry(detail_frame, font=("Arial", 17), bd=7, textvariable=section)
section_entry.grid(row=3, column=1, padx=2, pady=2)

contact_label = tk.Label(detail_frame, text="Contact", font=("Arial", 17), bg="lightgrey")
contact_label.grid(row=4, column=0, padx=2, pady=2)
contact_entry = tk.Entry(detail_frame, font=("Arial", 17), bd=7, textvariable=contact)
contact_entry.grid(row=4, column=1, padx=2, pady=2)

father_label = tk.Label(detail_frame, text="Father N", font=("Arial", 17), bg="lightgrey")
father_label.grid(row=5, column=0, padx=2, pady=2)
father_entry = tk.Entry(detail_frame, font=("Arial", 17), bd=7 ,textvariable=father)
father_entry.grid(row=5, column=1, padx=2, pady=2)

address_label = tk.Label(detail_frame, text="Address", font=("Arial", 17), bg="lightgrey")
address_label.grid(row=6, column=0, padx=2, pady=2)
address_entry = tk.Entry(detail_frame, font=("Arial", 17), bd=7, textvariable=address)
address_entry.grid(row=6, column=1, padx=2, pady=2)

gender_label = tk.Label(detail_frame, text="Gender", font=("Arial", 15), bg="lightgrey")
gender_label.grid(row=7, column=0, padx=2, pady=2)
gender_entry = ttk.Combobox(detail_frame, font=("Arial", 15),state="readonly",textvariable=gender)
gender_entry['values'] = ("Male","Female","Others")
gender_entry.grid(row=7, column=1, padx=2, pady=2)


dob_label = tk.Label(detail_frame, text="D-O-B", font=("Arial", 17), bg="lightgrey")
dob_label.grid(row=8, column=0, padx=2, pady=2)
dob_entry = tk.Entry(detail_frame, font=("Arial", 17), bd=7, textvariable=dob)
dob_entry.grid(row=8, column=1, padx=2, pady=2)



#Search Frame
search_frame = tk.LabelFrame(data_frame,  bd=10, relief=tk.GROOVE, bg="lightgrey")
search_frame.pack(side=tk.TOP, fill=tk.X)

search_label = tk.Label(search_frame, text="Search", font=("Arial", 14), bg="lightgrey")
search_label.grid(row=0, column=0, padx=2, pady=2) 

search_in = ttk.Combobox(search_frame, font=("Arial", 14), state="readonly", textvariable=search_by)
search_in['values'] = ("Roll No","Name","Class","Section","Contact","Father Name","D-O-B")
search_in.grid(row=0, column=1, padx=2, pady=2)




#--------------------------------------------#
#Database Frame
main_frame = tk.Frame(data_frame, bd=10, relief=tk.GROOVE, bg="lightgrey")
main_frame.pack(fill=tk.BOTH, expand=True)

y_scroll = tk.Scrollbar(main_frame, orient=tk.VERTICAL)
x_scroll = tk.Scrollbar(main_frame, orient=tk.HORIZONTAL)

student_table = ttk.Treeview(main_frame, columns=("roll","name","father","contact","address","gender","class","section","dob"), yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
y_scroll.config(command=student_table.yview)
x_scroll.config(command=student_table.xview)
y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
x_scroll.pack(side=tk.BOTTOM, fill=tk.X)


student_table.heading("roll", text="Roll No")
student_table.heading("name", text="Name")
student_table.heading("father", text="Father Name")
student_table.heading("class", text="Class")
student_table.heading("gender", text="Gender")
student_table.heading("section", text="Section")
student_table.heading("contact", text="Contact")
student_table.heading("address", text="Address")
student_table.heading("dob", text="D-O-B")



student_table['show'] = 'headings'

student_table.pack(fill=tk.BOTH, expand=True)



student_table.column("roll", width=100)
student_table.column("name", width=100)
student_table.column("father", width=100)
student_table.column("class", width=100)
student_table.column("gender", width=100)
student_table.column("section", width=100)
student_table.column("contact", width=100)
student_table.column("address", width=150)
student_table.column("dob", width=100)

#database
def fetch_data():

    conn = pymysql.connect(host="localhost", user="root", password="", database="data1")
    curr = conn.cursor()
    curr.execute("SELECT * FROM data")
    rows = curr.fetchall()
    if len(rows)!= 0:
        student_table.delete(*student_table.get_children())
        for row in rows:
            student_table.insert('', tk.END, values=row)
        conn.commit()
    conn.close()

def add_func():
    if rollno.get() == "" or name.get() == "" or father.get() == "" or class_.get() == "" or section.get() == "" or contact.get() == "" or address.get() == "" or gender.get() == "" or dob.get() == "":
        messagebox.showerror("Error","All fields are required")
    else:
        conn = pymysql.connect(host="localhost", user="root", password="", database="data1")
        curr = conn.cursor()
        curr.execute("INSERT INTO data VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)",(rollno.get(),name.get(),father.get(),contact.get(),address.get(),gender.get(),class_.get(),section.get(),dob.get()))
        conn.commit()
        conn.close() 
        fetch_data()
        clear_func()

def get_cursor(event):
    cursor_row = student_table.focus()
    contents = student_table.item(cursor_row)
    row = contents['values']
    rollno.set(row[0])
    name.set(row[1])
    father.set(row[2])
    contact.set(row[3])
    address.set(row[4])
    gender.set(row[5])
    class_.set(row[6])
    section.set(row[7])
    dob.set(row[8])

def clear_func():
    rollno.set("")
    name.set("")
    father.set("")
    contact.set("")
    address.set("")
    gender.set("")
    class_.set("")
    section.set("")
    dob.set("")

def update_func():
    conn = pymysql.connect(host="localhost", user="root", password="", database="data1")
    curr = conn.cursor()
    curr.execute("UPDATE data SET name=%s,FatherName=%s,contact=%s,address=%s,gender=%s,class=%s,section=%s,dob=%s WHERE rollno=%s",(name.get(),father.get(),contact.get(),address.get(),gender.get(),class_.get(),section.get(),dob.get(),rollno.get()))
    conn.commit()
    conn.close()
    fetch_data()
    clear_func()

def delete_func():
    conn = pymysql.connect(host="localhost", user="root", password="", database="data1")
    curr = conn.cursor()
    curr.execute("DELETE FROM data WHERE rollno=%s", rollno.get())
    conn.commit()
    conn.close()
    fetch_data()
    clear_func()

    

def search_func():
    conn = pymysql.connect(host="localhost", user="root", password="", database="data1")
    curr = conn.cursor()
    query = "SELECT * FROM data WHERE " + str(search_by.get()) + " LIKE '%" + str(search_entry.get()) + "%'"
    curr.execute(query)
    rows = curr.fetchall()
    if len(rows) != 0:
        student_table.delete(*student_table.get_children())
        for row in rows:
            student_table.insert('', tk.END, values=row)
        conn.commit()
    conn.close()


#--------------------------------------#

#---------------------------------------#

#Button Frame
btn_frame = tk.Frame(detail_frame, bd=10, relief=tk.GROOVE, bg="lightgrey")
btn_frame.place(x=20, y=415, width=360,height=100)

add_btn = tk.Button(btn_frame, text="Add", font=("Arial", 13), width=17, bg="lightgrey",command=add_func)
add_btn.grid(row=0, column=0, padx=2, pady=2)

update_btn = tk.Button(btn_frame, text="Update", font=("Arial", 13), width=17, bg="lightgrey", command=update_func)
update_btn.grid(row=0, column=1, padx=2, pady=2)

delete_btn = tk.Button(btn_frame, text="Delete", font=("Arial", 13), width=17, bg="lightgrey" ,command=delete_func)
delete_btn.grid(row=1, column=0, padx=2, pady=2)

clear_btn = tk.Button(btn_frame, text="Clear", font=("Arial", 13), width=17, bg="lightgrey" ,command=clear_func)
clear_btn.grid(row=1, column=1, padx=2, pady=2)

search_btn = tk.Button(search_frame, text="Search", font=("Arial", 13),width=14, bg="lightgrey" , command=search_func)
search_btn.grid(row=0, column=2, padx=2, pady=2)

showall_btn = tk.Button(search_frame, text="Show All", font=("Arial", 13),width=14, bg="lightgrey")
showall_btn.grid(row=0, column=3, padx=12, pady=2)


#------------------------------------------------#

fetch_data()
student_table.bind("<ButtonRelease-1>", get_cursor)



win.mainloop()