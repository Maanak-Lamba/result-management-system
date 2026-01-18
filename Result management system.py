import tkinter as tk
from tkinter import messagebox
import mysql.connector as conn

# ---------- DATABASE CONNECTION ----------
con = conn.connect(
    host="localhost",
    user="root",
    password="root",
    database="school"
)
cur = con.cursor(buffered=True)

# ---------- STUDENT LOGIN ----------
def login():
    win1 = tk.Tk()
    win1.geometry("400x300")
    win1.title("Student Result")

    tk.Label(win1, text="Enter Details", font="Arial 12 bold").grid(row=0, column=1)

    tk.Label(win1, text="Name").grid(row=1, column=0)
    tk.Label(win1, text="Roll No").grid(row=2, column=0)
    tk.Label(win1, text="Class").grid(row=3, column=0)

    e1 = tk.Entry(win1)
    e2 = tk.Entry(win1)
    e3 = tk.Entry(win1)

    e1.grid(row=1, column=1)
    e2.grid(row=2, column=1)
    e3.grid(row=3, column=1)

    def get_result():
        cur.execute(
            """SELECT Name, Class, RollNo, Maths, English, Science, Computer_Sc,
               (Maths+English+Science+Computer_Sc)*0.25
               FROM student_reportfinal
               WHERE Name=%s AND RollNo=%s AND Class=%s""",
            (e1.get(), e2.get(), e3.get())
        )

        result = cur.fetchone()

        if result:
            win2 = tk.Tk()
            win2.title("Result")
            headers = ["Name", "Class", "RollNo", "Maths", "English",
                       "Science", "Computer", "Percentage"]

            for i in range(len(headers)):
                tk.Label(win2, text=headers[i], font="Arial 10 bold").grid(row=0, column=i)
                tk.Label(win2, text=result[i]).grid(row=1, column=i)
        else:
            messagebox.showerror("Error", "No record found")

    tk.Button(win1, text="Get Result", command=get_result).grid(row=4, column=0)
    tk.Button(win1, text="Back", command=win1.destroy).grid(row=4, column=1)

# ---------- TEACHER LOGIN ----------
def teacher_login():
    win = tk.Tk()
    win.geometry("350x250")
    win.title("Teacher Login")

    tk.Label(win, text="Username").grid(row=1, column=0)
    tk.Label(win, text="Password").grid(row=2, column=0)

    u = tk.Entry(win)
    p = tk.Entry(win, show="*")

    u.grid(row=1, column=1)
    p.grid(row=2, column=1)

    def verify():
        if u.get() == "admin" and p.get() == "admin":
            teacher_panel()
            win.destroy()
        else:
            messagebox.showerror("Error", "Invalid credentials")

    tk.Button(win, text="Login", command=verify).grid(row=3, column=1)

# ---------- TEACHER PANEL ----------
def teacher_panel():
    win = tk.Tk()
    win.geometry("400x300")
    win.title("Teacher Panel")

    tk.Button(win, text="Insert Data", width=20, command=insert_data).pack(pady=10)
    tk.Button(win, text="Update Data", width=20, command=update_data).pack(pady=10)
    tk.Button(win, text="Delete Data", width=20, command=delete_data).pack(pady=10)

# ---------- INSERT ----------
def insert_data():
    win = tk.Tk()
    win.title("Insert Record")

    labels = ["Name", "Class", "Roll No", "Maths", "English", "Science", "Computer"]
    entries = []

    for i, text in enumerate(labels):
        tk.Label(win, text=text).grid(row=i, column=0)
        e = tk.Entry(win)
        e.grid(row=i, column=1)
        entries.append(e)

    def save():
        cur.execute(
            """INSERT INTO student_reportfinal
               VALUES (%s,%s,%s,%s,%s,%s,%s)""",
            tuple(e.get() for e in entries)
        )
        con.commit()
        messagebox.showinfo("Success", "Record Inserted")
        win.destroy()

    tk.Button(win, text="Save", command=save).grid(row=8, column=1)

# ---------- UPDATE ----------
def update_data():
    win = tk.Tk()
    win.title("Update Record")

    tk.Label(win, text="New Name").grid(row=0, column=0)
    tk.Label(win, text="Roll No").grid(row=1, column=0)

    name = tk.Entry(win)
    roll = tk.Entry(win)

    name.grid(row=0, column=1)
    roll.grid(row=1, column=1)

    def update():
        cur.execute(
            "UPDATE student_reportfinal SET Name=%s WHERE RollNo=%s",
            (name.get(), roll.get())
        )
        con.commit()
        messagebox.showinfo("Updated", "Record Updated")
        win.destroy()

    tk.Button(win, text="Update", command=update).grid(row=2, column=1)

# ---------- DELETE ----------
def delete_data():
    win = tk.Tk()
    win.title("Delete Record")

    tk.Label(win, text="Roll No").grid(row=0, column=0)
    roll = tk.Entry(win)
    roll.grid(row=0, column=1)

    def delete():
        cur.execute("DELETE FROM student_reportfinal WHERE RollNo=%s", (roll.get(),))
        con.commit()
        messagebox.showinfo("Deleted", "Record Deleted")
        win.destroy()

    tk.Button(win, text="Delete", command=delete).grid(row=1, column=1)

# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.geometry("400x300")
root.title("Result Management System")

tk.Label(root, text="Welcome", font="Arial 20 bold").pack(pady=20)
tk.Button(root, text="Student", width=20, command=login).pack(pady=10)
tk.Button(root, text="Teacher", width=20, command=teacher_login).pack(pady=10)

root.mainloop()
