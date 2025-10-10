# from tkinter import *
# star=Tk()
# star.geometry("400x400")
# star.title("Star Create")
# c=Canvas(star, height=400, width=400)
# c.pack()
# c.create_rectangle(100,300,300,100, fill="red")
# c.create_polygon([200, 100, 220, 150, 300, 150, 235, 200, 255, 300,200, 240, 145, 300, 165, 200,100, 150,180, 150], fill="yellow")
# star.mainloop()

# list=[1,2,3,4,5]
# list=[0]
# for i in list 

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# c=Canvas(me, width=300, height=300)
# c.pack()
# c.create_oval(100,300,300,100, width=3, fill="red")
# c.create_arc(100, 300, 300, 100, fill="yellow", start=0, extent=-90)
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# sam=Tk()
# sam.geometry("400x400")
# ck=IntVar()
# ja=IntVar()
# c=IntVar()
# def clk():
#     if ck.get()==1:
#         messagebox.showinfo("Hello", "You entered python")
#     elif ja.get()==1:
#         messagebox.showinfo("Hello", "You entered Java")
#     elif c.get()==1:
#         messagebox.showinfo("Hello", "You entered C")    
#     else:
#         pass
# ch=Checkbutton(sam, text="Python", variable=ck, onvalue=1, offvalue=0, width=5)
# ch1=Checkbutton(sam, text="Java", variable=ja, onvalue=1, offvalue=0, width=5)
# ch2=Checkbutton(sam, text="C++", variable=c, onvalue=1, offvalue=0, width=5)
# cb=Button(sam, text="Submit", width=5, command=clk)

# ch.pack()
# ch1.pack()
# ch2.pack()
# cb.pack()
# sam.mainloop()

# from tkinter import *
# from tkinter import messagebox
# r=Tk()
# r.geometry("400x400")
# def msg():
#     messagebox.showwarning("Hello", "Entered wrong")
# r1=Radiobutton(r, text="Male", value=1)
# r2=Radiobutton(r, text="Female", value=2, command=msg)
# r1.pack()
# r2.pack()
# r.mainloop()

# from tkinter import *
# from tkinter import messagebox
# course=Tk()
# course.geometry("400x400")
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
# course.mainloop()

# from tkinter import *
# my=Tk()
# my.geometry("400x400")
# my.title("Hotel")
# input=StringVar()
# def delete():
#     lb.delete(ANCHOR)
# def insert():
#     lb.insert(END, input.get())
# e=Entry(my, textvariable=input)
# e.pack()
# lb=Listbox(my, height=10, width=30)
# lb.insert(1, "dosai")
# lb.insert(2, "idly")
# lb.insert(3, "parotta")
# lb.pack()
# db=Button(my, text="delete", width=5, command=delete)
# dbi=Button(my, text="insert", width=5, command=insert)
# db.pack()
# dbi.pack()
# my.mainloop()


# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# menubar=Menu(me)
# file=Menu(menubar)
# file.add_command(label="cut")
# file.add_command(label="copy")
# file.add_command(label="paste")
# file.add_separator()
# file.add_command(label="undo")
# file.add_command(label="redo")
# menubar.add_cascade(label="Exit", menu=file)
# me.config(menu=menubar)
# me.mainloop()

# from tkinter import *
# my=Tk()
# my.geometry("400x400")
# var=StringVar()
# evar=StringVar()
# def inser():
#   ans=evar.get()
#   var.set(ans)
# msg=Message(my, textvariable=var, relief=RAISED)
# msg.pack()
# e=Entry(my, textvariable=evar)
# e.pack()
# b=Button(my, text="Send", command=inser)
# b.pack()
# my.mainloop()


# from tkinter import *
# me=Tk()
# me.title("Sample")
# me.geometry("400x400")
# l1=Label(me, text="Label 1")
# l2=Label(me, text="Label 2")
# l3=Label(me, text="Label 3")
# l4=Label(me, text="Label 4")
# l5=Label(me, text="Label 5")
# l1.place(x=20, y=50)
# l2.place(x=40, y=60)
# l3.place(x=60, y=70)
# l4.place(x=70, y=80)
# l5.place(x=90, y=100)
# me.mainloop()

# from tkinter import *
# from PIL import Image, ImageTk
# me=Tk()
# im=Image.open("main/dog.jpg")
# img=ImageTk.PhotoImage(im)
# l=Label(me, image=img)
# l.pack()
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# me.title("Table")
# l1=Label(me, text="label=1")
# l2=Label(me, text="label=2")
# l3=Label(me, text="label=3")
# l4=Label(me, text="label=4")
# l5=Label(me, text="label=5")
# l6=Label(me, text="label=6")
# l7=Label(me, text="label=7")
# l1.place(x=0, y=0)
# l2.place(x=350, y=30)
# l3.place(x=0, y=60)
# l4.place(x=350, y=100)
# l5.place(x=0, y=150)
# l6.place(x=350, y=180)
# l7.place(x=0, y=250)
# me.mainloop()

# from tkinter import *
# from PIL import Image, ImageTk
# from tkinter import messagebox
# name=Tk()
# name.title("Dog")
# imag=Image.open("main/dogc.jpg")
# img=ImageTk.PhotoImage(imag)
# l=Label(name, image=img)
# l.pack()
# def doginfo():
#     messagebox.showinfo("Stray Dog", "A stray dog is a domesticated dog that is lost, abandoned, or without a permanent owner and home, often scavenging for food and shelter in urban or rural environments. While the term can broadly refer to any dog not under human control, it specifically implies an animal that was once part of a domestic setting but is now living independently.")
# b=Button(name, text="Click here to know about stray dog", fg="white", bg="black", command=doginfo)
# b.pack()
# name.mainloop()

# from tkinter import *
# from tkinter import messagebox
# v=Tk()
# v.title("V Sahpe")
# v.geometry("400x400")      
# b1=Button(v, text="Label1")
# b2=Button(v, text="Label2")
# b3=Button(v, text="Label3")
# b4=Button(v, text="Label4")
# b5=Button(v, text="Label5")
# b6=Button(v, text="Label6")
# b7=Button(v, text="Label7")
# b1.place(x=50, y=0)
# b2.place(x=70, y=30)
# b3.place(x=80, y=60)
# b4.place(x=130, y=80)
# b5.place(x=180, y=60)
# b6.place(x=200, y=30)
# b7.place(x=230, y=0)
# v.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# c=Canvas(me, width=50, height=50)
# c.create_oval(10,50,60,80, fill="red")
# c.pack()
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# me.title("Sample")
# input=StringVar()
# l=Listbox(me, width=20)
# l.insert(1, "Dosai")
# l.insert(2, "Parotta")
# l.insert(3, "Idly")
# l.pack()
# e=Entry(me, textvariable=input)
# e.pack()
# def dele():
#     l.delete(ANCHOR)
# def inser():
#     l.insert(END, input)
#     input.set("")   
# ld=Button(me, text="Delete", command=dele)
# li=Button(me, text="Insert", command=inser)
# ld.pack()
# li.pack()
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# me=Tk()
# me.geometry("500x500")
# input=StringVar()
# l=Label(me, text="Enter your name")
# l.pack()
# e=Entry(me, textvariable=input)
# e.pack()
# def name():
#     messagebox.showinfo("Hello", input.get())
# la=Button(me, text="Submit", command=name)
# la.pack()
# pn=IntVar()
# ja=IntVar()
# da=IntVar()
# def my():
#     if pn.get()==1:
#         messagebox.showinfo("Hello", "python")
#     else:
#         pass
# py=Checkbutton(me, text="Python", variable=pn, onvalue=1, offvalue=0)
# pj=Checkbutton(me, text="Java")
# pd=Checkbutton(me, text="data")
# py.pack()
# pj.pack()
# pd.pack()
# b=Button(me, text="submit", command=my)
# b.pack()
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# menubar=Menu(me)
# file=Menu(menubar)
# file.add_command(label="Copy")
# file.add_command(label="Cut")
# file.add_command(label="Paste")
# file.add_separator()
# file.add_command(label="Exit")
# menubar.add_cascade(label="Edit", menu=file)
# me.config(menu=menubar)
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# menubar=Menu(me)
# file=Menu(menubar)
# file.add_command(label="Copy")
# file.add_command(label="Cut")
# file.add_command(label="Paste")
# file.add_separator()
# file.add_command(label="Exit")
# menubar.add_cascade(label="Edit", menu=file)
# me.config(menu=menubar)
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# v=StringVar()
# ev=StringVar()
# ms=Message(me, textvariable=v, relief=RAISED)
# ms.pack()
# e=Entry(me, textvariable=ev)
# e.pack()
# def inser():
#     ans=e.get()
#     v.set(ev)
# b=Button(me, text="send",command=inser)
# b.pack()
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# out=StringVar()
# inpu=StringVar()
# ms=Message(me, textvariable=out, relief=RAISED)
# ms.pack()
# e=Entry(me, textvariable=inpu)
# e.pack()
# def inser():
#     ans=inpu.get()
#     out.set(ans)
# b=Button(me, text="send", command=inser)
# b.pack()
# me.mainloop()

# from tkinter import *
# from PIL import Image, ImageTk
# me=Tk()
# me.geometry("400x400")
# i=Image.open("main/dogc.jpg")
# img=ImageTk.PhotoImage(i)
# l=Label(me, image=img)
# l.pack()
# me.mainloop()

# from tkinter import *
# from PIL import Image, ImageTk
# me=Tk()
# me.geometry("400x400")
# image=Image.open("main/dog.jpg")
# im=ImageTk.PhotoImage(image)
# l=Label(me, image=im)
# l.pack()
# me.mainloop()

