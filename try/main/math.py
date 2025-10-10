# from tkinter import *
# my = Tk()
# my.geometry('400x500')
# my.title("Web Page")
# def clk():
#     l=Label(my, text="Already Clicked")
#     l.pack()
# l = Label(my, text="Happy Morning", font=("Time New Roman", 18), bg="violet", fg="blue", height=1, width=0)
# l.pack()
# c=Canvas(my, width=400, height=400)
# c.pack()
# c.create_rectangle(100,300,300,100, fill="skyblue", outline="blue", width=5)
# c.create_oval(100,300,300,100, fill="lightgreen", outline="orange", width=5)
# c.create_line(100,100,0,0, fill="red", width=5, dash=5)
# c.create_line(300,100,400,0, fill="red", width=5, dash=5)
# c.create_line(100,300,0,400, fill="red", width=5, dash=5)
# c.create_line(300,300,400,400, fill="red", width=5, dash=5)
# b=Button(my, text="Click Me", font=("Times New Roman", 12), bg="black", fg="purple", width=10, activebackground="blue", activeforeground="white", command=clk)
# b.pack()
# my.mainloop()

from tkinter import *
from tkinter import messagebox
course=Tk()
course.geometry("400x400")
def name():
    out=e.get()
    messagebox.showinfo("Hello", out)
l1=Label(course, text="Enter Your Name")
l1.pack()
e=Entry(course)
e.pack()
but=Button(course, text="Submit", command=name)
but.pack()
l=Label(course, text="Choose Your Course", font=("Times New Roman", 15), bg="green", fg="yellow", width=15)
l.pack(side=TOP)
chk=IntVar()
jv=IntVar()
dy=IntVar()
def pt():
    if chk.get()==1 and dy.get()==1 and jv.get()==1:
        messagebox.showinfo("Hello", "You Entered Three Box")
    elif chk.get()==1 and jv.get()==1:
        messagebox.showinfo("Hello", "You Entered Two Box")
    elif chk.get()==1 and dy.get()==1:
        messagebox.showinfo("Hello", "You Entered Two Box")
    elif jv.get()==1 and dy.get()==1:
        messagebox.showinfo("Hello", "You Entered Two Box")
    elif chk.get()==1:
        messagebox.showinfo("Hello", "You Entered Python")
    elif jv.get()==1:
        messagebox.showinfo("Hello", "You Entered Java")
    elif dy.get()==1:
        messagebox.showinfo("Hello", "You Entered Data Analyst")
    else:        
        messagebox.showinfo("Hello", "No one selected")  
py=Checkbutton(course, text="Python", variable=chk, onvalue=1, offvalue=0, width=6)
ja=Checkbutton(course, text="Java", variable=jv, onvalue=1, offvalue=0, width=6)
da=Checkbutton(course, text="Data Analyst", variable=dy,onvalue=1, offvalue=0, width=8)
bt=Button(course, text="Submit", bg="black", fg="white", width=8, command=pt)
py.pack()
ja.pack()
da.pack()
bt.pack()
l=Label(course, text="Gender", font="calibri", bg="purple", fg="white", width=10)
def g():
    messagebox.showinfo("Hello", "You Entered Male")
def g1():
    messagebox.showinfo("Hello", "You Entered Female")
rd=Radiobutton(course, text="Male", value=1)
rd1=Radiobutton(course, text="Female", value=2, command=g1)
rdb=Button(course, text="sumbit", command=g)
l.pack()
rd.pack()
rd1.pack()
rdb.pack()
course.mainloop()