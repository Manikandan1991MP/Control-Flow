# from tkinter import *
# from tkinter import messagebox
# course=Tk()
# course.geometry("400x400")
# course.title("Fill Your Details")
# def name():
#     out=e.get()
#     messagebox.showinfo("Hello", out)
# l1=Label(course, text="Enter Your Name", font="calibri", bg="purple", fg="white", width=15)
# l1.pack(anchor=W)
# e=Entry(course)
# e.pack()
# bt=Button(course, text="Submit", bg="black", fg="white", width=8, command=name)
# bt.pack()
# l=Label(course, text="Choose Your Course", font="calibri", bg="purple", fg="white", width=15)
# l.pack(anchor=W)
# chk=IntVar()
# jv=IntVar()
# dy=IntVar()
# def pt():
#     if chk.get()==1 and dy.get()==1 and jv.get()==1:
#         messagebox.showinfo("Hello", "You Entered Three Box")
#     elif chk.get()==1 and jv.get()==1:
#         messagebox.showinfo("Hello", "You Entered Two Box")
#     elif chk.get()==1 and dy.get()==1:
#         messagebox.showinfo("Hello", "You Entered Two Box")
#     elif jv.get()==1 and dy.get()==1:
#         messagebox.showinfo("Hello", "You Entered Two Box")
#     elif chk.get()==1:
#         messagebox.showinfo("Hello", "You Entered Python")
#     elif jv.get()==1:
#         messagebox.showinfo("Hello", "You Entered Java")
#     elif dy.get()==1:
#         messagebox.showinfo("Hello", "You Entered Data Analyst")
#     else:        
#         messagebox.showinfo("Hello", "No one selected")
# py=Checkbutton(course, text="Python", variable=chk, onvalue=1, offvalue=0, width=6)
# ja=Checkbutton(course, text="Java", variable=jv, onvalue=1, offvalue=0, width=6)
# da=Checkbutton(course, text="Data Analyst", variable=dy,onvalue=1, offvalue=0, width=8)
# bt=Button(course, text="Submit", bg="black", fg="white", width=8, command=pt)
# py.pack()
# ja.pack()
# da.pack()
# bt.pack()
# l=Label(course, text="Gender", font="calibri", bg="purple", fg="white", width=15)
# def g():
#     messagebox.showinfo("Hello", "You Entered Male")
# def g1():
#     messagebox.showinfo("Hello", "You Entered Female")
# rd=Radiobutton(course, text="Male", value=1)
# rd1=Radiobutton(course, text="Female", value=2, command=g1)
# rdb=Button(course, text="sumbit", bg="black", fg="white", width=8, command=g)
# l.pack(anchor=W)
# rd.pack()
# rd1.pack()
# rdb.pack()
# course.mainloop()


# from tkinter import *
# menu=Tk()
# menu.geometry("400x400")
# input=StringVar()
# def inm():
#    lm.insert(END, input.get())
#    input.set("")
# e=Entry(menu, textvariable=input)
# e.pack()
# def de():
#    lm.delete(ANCHOR)
# Label(menu, text="Selectyou Food").pack()
# lm=Listbox(menu, width=30, height=20)
# lm.insert(1, "Pasta")
# lm.insert(2, "Dosai")
# lm.insert(3, "Idly")
# lm.pack()
# db=Button(menu, text="delete", command=de)
# di=Button(menu, text="Insert", command=inm)
# db.pack()
# di.pack()
# menu.mainloop()

# from tkinter import *
# menu=Tk()
# menu.geometry("400x400")
# Label(menu, text="Enter Your Food").pack()
# llm=Listbox(menu, width=30, height=10)
# llm.insert(1, "Parotta")
# llm.insert(2, "Idly")
# llm.insert(3, "Sampar rice")
# llm.pack()
# menu.mainloop()

# from tkinter import *
# from tkinter import messagebox
# menu=Tk()
# menu.geometry("400x400")
# input=StringVar()
# lm=Label(menu, text="Enter Your Menu").pack()
# lb=Listbox(menu, height=10, width=20)
# lb.insert(1, "doasi")
# lb.insert(1, "idly")
# lb.insert(1, "parotta")
# lb.pack()
# e=Entry(menu, textvariable=input)
# e.pack()
# def delet():
#     lb.delete(ANCHOR)
# def inser():
#     value=input.get()
#     if value in lb.get:
#         messagebox.showerror("Hello", "U already added")
#     else:
#         if value:
#             lb.insert(END,value)
#         input.set("")
# ld=Button(menu, text="delete", width=5, command=delet)
# li=Button(menu, text="insert", width=5, command=inser)
# ld.pack()
# li.pack()
# menu.mainloop()


