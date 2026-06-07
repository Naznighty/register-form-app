from tkinter import *
import sqlite3
import csv
import os
from tkinter.filedialog import asksaveasfile

# Database setup - uses a local path relative to the script
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "form.db")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS user(
    code TEXT PRIMARY KEY,
    name TEXT,
    family TEXT,
    web TEXT,
    network TEXT,
    programming TEXT,
    age TEXT)""")


def cs():
    dsp2 = Label(root, fg='#3D0A35', bg='#F1ACE7', height=8, width=25, font=('Arial', 18, 'bold'))
    dsp2.place(x=300, y=400)


def ckst(i, o, p):
    global a, b, c
    a = 'web' if i == 1 else ''
    b = 'network' if o == 1 else ''
    c = 'programming' if p == 1 else ''
    return i, o, p


def imp():
    x = inp1.get()
    y = inp2.get()
    z = inp3.get()
    ckst(x, y, z)
    d = inp.get()
    cs()
    dsp2 = Label(
        root,
        text=eds1.get() + ('\n' + eds2.get()) + ('\n' + eds3.get()) +
             ('\n' + a) + ('\n' + b) + ('\n' + c) + ('\n' + d),
        fg='#3D0A35', bg='#F1ACE7', font=('Arial', 18, 'bold')
    )
    dsp2.place(x=400, y=400)
    t1 = [eds1.get(), eds2.get(), eds3.get(), a, b, c, d]
    cur.execute("INSERT INTO user VALUES(?, ?, ?, ?, ?, ?, ?)", t1)
    conn.commit()


def dell():
    cs()
    y = []
    cur.execute("SELECT * FROM user")
    o = cur.fetchall()
    z = eds1.get()
    for i in o:
        y.append(i[0])
    if z in y:
        cur.execute("DELETE FROM user WHERE code=?", [z])
        dsp2 = Label(root, text='Deleted', bg='#F1ACE7', fg='#3D0A35', font=('Arial', 18, 'bold'))
        dsp2.place(x=400, y=400)
        conn.commit()
        eds1.delete(0, END)
        eds2.delete(0, END)
        eds3.delete(0, END)
        inp1.set(0)
        inp2.set(0)
        inp3.set(0)
        inp.set('Age 20-30')
    else:
        dsp2 = Label(root, text="This code doesn't exist", bg='#F1ACE7', fg='#3D0A35', font=('Arial', 18, 'bold'))
        dsp2.place(x=400, y=400)


def register():
    filename = asksaveasfile(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
    if filename:
        writer = csv.writer(filename)
        writer.writerow([
            eds1.get(),
            eds2.get(),
            eds3.get(),
            inp.get(),
            inp1.get(),
            inp2.get(),
            inp3.get(),
        ])
        filename.close()


# --- Main Window ---
root = Tk()
root.geometry('880x650')
root.title('Register Form')
root.configure(bg='#F1ACE7', borderwidth=5, highlightthickness=7, highlightcolor='#3D0A35')

# National Code
lds1 = Label(root, text='National code: ', height=1, bg='#F1ACE7', width=15, fg='#3D0A35', font=('Arial', 18, 'bold'))
lds1.grid(row=0, column=0)
eds1 = Entry(root, font=('Arial', 18, 'bold'))
eds1.grid(row=0, column=2, padx=10, pady=5)

# Name
lds2 = Label(root, text='Name: ', height=1, bg='#F1ACE7', width=7, fg='#3D0A35', font=('Arial', 18, 'bold'))
lds2.grid(row=1, column=0)
eds2 = Entry(root, font=('Arial', 18, 'bold'))
eds2.grid(row=1, column=2, padx=10, pady=5)

# Lastname
lds3 = Label(root, text='Lastname: ', height=1, bg='#F1ACE7', width=7, fg='#3D0A35', font=('Arial', 18, 'bold'))
lds3.grid(row=2, column=0)
eds3 = Entry(root, font=('Arial', 18, 'bold'))
eds3.grid(row=2, column=2, padx=10, pady=5)

# Field Checkboxes
lds4 = Label(root, text='Choose your field: ', bg='#F1ACE7', fg='#3D0A35', font=('Arial', 18, 'bold'))
lds4.grid(row=6, column=0)
inp1 = IntVar()
inp2 = IntVar()
inp3 = IntVar()

chb1 = Checkbutton(root, text='Web', activebackground='pink', bg='#F1ACE7', fg='#3D0A35', variable=inp1, font=('Arial', 18, 'bold'))
chb1.grid(row=7, column=1)
chb2 = Checkbutton(root, text='Network', bg='#F1ACE7', fg='#3D0A35', variable=inp2, font=('Arial', 18, 'bold'))
chb2.grid(row=7, column=2)
chb3 = Checkbutton(root, text='Programming', bg='#F1ACE7', fg='#3D0A35', variable=inp3, font=('Arial', 18, 'bold'))
chb3.grid(row=7, column=3)

# Age Radio Buttons
lds5 = Label(root, text='Enter your age: ', bg='#F1ACE7', fg='#3D0A35', font=('Arial', 18, 'bold'))
lds5.grid(row=8, column=0)
inp = StringVar()
inp.set('Age 20-30')

r1 = Radiobutton(root, text='Age 20-30', bg='#F1ACE7', fg='#3D0A35', variable=inp, value='age 20-30', font=('Arial', 18, 'bold'))
r1.grid(row=9, column=1)
r2 = Radiobutton(root, text='Age 30-40', bg='#F1ACE7', fg='#3D0A35', variable=inp, value='age 30-40', font=('Arial', 18, 'bold'))
r2.grid(row=9, column=2)
r3 = Radiobutton(root, text='Age 40-50', bg='#F1ACE7', fg='#3D0A35', variable=inp, value='age 40-50', font=('Arial', 18, 'bold'))
r3.grid(row=9, column=3)

# Buttons
im = Button(root, text='Import', bd=6, fg='#3D0A35', bg='#F1ACE7', font=('Times New Roman', 18, 'bold'), command=imp)
im.place(x=300, y=300)
btn_delete = Button(root, text='Delete', bd=6, fg='#3D0A35', bg='#F1ACE7', font=('Times New Roman', 18, 'bold'), command=dell)
btn_delete.place(x=500, y=300)
btn_register = Button(root, text='Register', bd=6, fg='#3D0A35', bg='#F1ACE7', font=('Times New Roman', 18, 'bold'), command=register)
btn_register.place(x=400, y=350)

root.mainloop()
