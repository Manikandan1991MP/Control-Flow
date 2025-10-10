# # from tkinter import *
# # sample=Tk()
# # sample.geometry("400x500")
# # sample.title("Exercise")
# # lb=Label(sample, text="Welcome to our Asscoiation", font=("Times New Roman", 15), bg="purple", fg="white", width=20)
# # lb.pack()
# # c=Canvas(sample, height=400, width=400)
# # c.pack()
# # c.create_rectangle(100,300,300,100, fill="orange", outline="black", width=5)
# # c.create_rectangle(80,250,250,50, fill="yellow", outline="black", width=5)
# # c.create_rectangle(150,200,100,100, fill="white", outline="black", width=5)
# # b=Button(sample, text="Click Here", font=("calibri", 15), bg="blue", fg="black")
# # b.pack()
# # sample.mainloop()

# from tkinter import *
# from tkinter import messagebox
# course=Tk()
# course.geometry("400x400")
# chk=IntVar()
# jv=IntVar()
# dy=IntVar()
# def pt():
#     if chk.get()==1:
#         messagebox.showinfo("Hello", "You Entered Python")
#     elif jv.get()==1:
#         messagebox.showinfo("Hello", "You Entered Java")
#     elif dy.get()==1:
#         messagebox.showinfo("Hello", "You Entered Data Analyst")
#     elif chk.get()==1 and dy.get()==1 and jv.get()==1:
#         messagebox.showinfo("Hello", "You Entered Three Box")
#     elif chk.get()==1 and jv.get()==1:
#         messagebox.showinfo("Hello", "You Entered Two Box")
#     elif chk.get()==1 and dy.get()==1:
#         messagebox.showinfo("Hello", "You Entered Two Box")
#     elif jv.get()==1 and dy.get()==1:
#         messagebox.showinfo("Hello", "You Entered Two Box")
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
# ch=Tk()
# ch.geometry("400x400")
# input=StringVar()
# e=Entry(ch, textvariable=input)
# e.pack()
# def de():
#     lm.delete(ANCHOR)
# def ins():
#     lm.insert(END, input.get())
# lm=Listbox(ch, height=20, width=20)
# lm.insert(1, "Dosai")
# lm.insert(2, "Idly")
# lm.insert(3, "Parotta")
# lm.pack()
# lmb=Button(ch, text="delete", width=5, command=de)
# lmi=Button(ch, text="insert", width=5, command=ins)
# lmb.pack()
# lmi.pack()
# ch.mainloop()

# from tkinter import *
# tx=Tk()
# tx.geometry("400x400")
# menubar=Menu(tx)
# file=Menu(menubar)
# file.add_command(label="Cut")
# file.add_command(label="Copy")
# file.add_command(label="Paste")
# file.add_separator()
# file.add_command(label="Undo")
# file.add_command(label="Redo")
# menubar.add_cascade(label="Edit", menu=file)
# tx.config(menu=menubar)
# tx.mainloop()

# from tkinter import *
# sam=Tk()
# sam.geometry("400x400")
# menubar=Menu(sam)
# file=Menu(menubar)
# file.add_command(label="Cut")
# file.add_command(label="Copy")
# file.add_command(label="Paste")
# file.add_separator()
# file.add_command(label="Undo")
# file.add_command(label="Redo")
# menubar.add_cascade(label="Edit", menu=file)

# menubar.add_cascade(label="Save", menu=file)
# sam.config(menu=menubar)
# sam.mainloop()


# from tkinter import *
# samp=Tk()
# samp.geometry("400x400")
# var=StringVar()
# evar=StringVar()
# def insert():
#     ans=evar.get()
#     var.set(ans)
# hi=Message(samp, textvariable=var, relief=RAISED, width=25)
# e=Entry(samp, textvariable=evar)
# eb=Button(samp, text="Send", command=insert)
# hi.pack(padx=10, pady=10)
# e.pack()
# eb.pack()
# samp.mainloop()


# from tkinter import *
# my=Tk()
# my.geometry("400x400")
# var=StringVar()
# evar=StringVar()
# def insert():
#     ans=evar.get()
#     var.set(ans)
# msg=Message(my, textvariable=var, relief=RAISED, width=100)
# e=Entry(my, textvariable=evar)
# db=Button(my, text="Send", command=insert)
# msg.pack(pady=10)
# e.pack(pady=10)
# db.pack(pady=10)
# my.mainloop()

# s2 = "---Python---"
# result2 = s2.strip("-")
# print(f"Original: '{s2}'")
# print(f"Stripped: '{result2}'")

# ***************************************
# Labe alignement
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

# CLICK THE IMAGE TO KNOW About the INFO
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

# import tkinter as tk
# from tkinter import messagebox
# import qrcode
# from PIL import Image, ImageTk
# def genq():
#     data=entry.get()
#     if data.strip()=="":
#         messagebox.showwarning("Input Error", "Please enter sommr text or url!")
#         return
#     qr=qrcode.QRCode(version=1, box_size=10, border=5)
#     qr.add_data(data)
#     qr.make(fit=True)
#     img=qr.make_image(fill="black", back_color="white")
#     img.save("qrcode.png")
#     qr_img=ImageTk.PhotoImage(Image.open("qrcode.png"))
#     qr_label.config(image=qr_img)
#     qr_label.image = qr_img
# root=tk.Tk()
# root.title("QR Code Generator")
# root.geometry("400x500")
# tk.Label(root, text="Enter Text/URL:", font=("Arial", 12)). pack(pady=10)
# entry=tk.Entry(root, width=40)
# entry.pack(pady=5)
# btn=tk.Button(root, text="Generate QR Code", command=genq)
# btn.pack(pady=10)
# qr_label=tk.Label(root)
# qr_label.pack(pady=20)
# root.mainloop()

# from tkinter import *
# from tkinter import messagebox
# import qrcode
# from PIL import Image, ImageTk
# def qrgen():
#     data=e.get()
#     if data.strip()=="":
#         messagebox.showerror("Input Error", "Please enter some text or URl!")
#         return
#     qr=qrcode.QRCode(version=1, box_size=10, border=5)
#     qr.add_data(data)
#     qr.make(fit=True)
#     img=qr.make_image(fill="black", back_color="white")
#     img.save("qrcode.png")
#     qrim=ImageTk.PhotoImage(Image.open("qrcode.png"))
#     qr_label.config(image=qrim)
#     qr_label.image=qrim
# me=Tk()
# me.geometry("400x500")
# l=Label(me, text="Enter your text/url:")
# l.pack()
# e=Entry(me, width=10)
# e.pack()
# b=Button(me, text="Generate Qr code", command=qrgen)
# b.pack()
# qr_label=Label(me)
# qr_label.pack()
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# import qrcode
# from PIL import Image, ImageTk
# def qrc():
#     data=e.get()
#     if data.strip()=="":
#         messagebox.showerror("Inpur Value Erroe", "Pls Enter some text or URL!")
#         return
#     qr=qrcode.QRCode(version=1, box_size=10, border=5)
#     qr.add_data(data)
#     qr.make(fit=True)
#     img=qr.make_image(fill="black", back_color="white")
#     img.save("qrcode.png")
#     qrim=ImageTk.PhotoImage(Image.open("qrcode.png"))
#     qr_label.config(image=qrim)
#     qr.label.image=qrim
# me=Tk()
# me.geometry("400x500")
# l=Label(me, text="Enter your text/url:")
# l.pack()
# e=Entry(me)
# e.pack()
# b=Button(me, text="genQ", command=qrc)
# b.pack()
# qr_label=Label(me)
# qr_label.pack()
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# import qrcode
# from PIL import Image, ImageTk
# def qrgen():
#     ans=e.get()
#     if ans.strip()=="":
#         messagebox.showerror("Input Error", "Pls enter some txt or URL!:")
#         return
#     qr=qrcode.QRCode(version=1, box_size=10, border=5)
#     qr.add_data(ans)
#     qr.make(fit=True)
#     img=qr.make_image(fill="black", back_color="white")
#     img.save("qrcode.png")
#     qim=ImageTk.PhotoImage(Image.open("qrcode.png"))
#     qr_label.config(image=qim)
#     qr_label.image=qim
# me=Tk()
# me.geometry("400x500")
# l=Label(me, text="Enter ur txt or url:")
# l.pack()
# e=Entry(me)
# e.pack()
# b=Button(me, text="QRGEN", command=qrgen)
# b.pack()
# qr_label=Label(me)
# qr_label.pack()
# me.mainloop()


# from tkinter import *
# from tkinter import messagebox
# import qrcode
# from PIL import Image, ImageTk
# def qrg():
#     ans=e.get()
#     if ans.strip()=="":
#         messagebox.showerror("In err", "pls enter txt or utl:")
#         return
#     qr=qrcode.QRCode(version=1, box_size=10, border=5)
#     qr.add_data(ans)
#     qr.make(fit=True)
#     img=qr.make_image(fill="balck", back_color="white")
#     img.save("qrcode.png")
#     qrim=ImageTk.PhotoImage(Image.open("qrcode.png"))
#     qr_label.config(image=qrim)
#     qr_label.image=qrim
# me=Tk()
# me.geometry("400x500")
# l=Label(me, text="Enter ur txt")
# l.pack()
# e=Entry(me)
# e.pack()
# b=Button(me, text="QRCODEGE", command=qrg)
# b.pack()
# qr_label=Label(me)
# qr_label.pack()
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# class account():
#     def __init__(self, balance=0):
#         self.balance=balance
#     def deposit(self, amount):
#         if amount>0:
#             self.balance+=amount
#             return True
#         return False
#     def withdraw(self, amount):
#         if 0<amount <=self.balance:
#             self.balance-=amount
#             return True
#         return False
#     def get_balance(self):
#         return self.balance
# acc=account(1000)
# def dep_money():
#     try:
#         amt=float(entry_amount.get())
#         if acc.deposit(amt):
#             messagebox.showinfo("Success", f"Deposited{amt}")
#             update_balance()
#         else:
#             messagebox.showerror("error", "Enter Val Amount")
#     except ValueError:
#         messagebox.showerror("Error", "Inv input")
# def dep_with():
#     try:
#         amt=float(entry_amount.get())
#         if acc.withdraw(amt):
#             messagebox.showwarning("seucc", f"withdrawn{amt}")
#             update_balance()
#         else:
#             messagebox.showerror("Error", "Inv input")
#     except ValueError:
#         messagebox.showerror("Error", "Inv input")
# def update_balance():
#     lb1_balance.config(text=f"Current Balbencae: ${acc.get_balance()}")
# me=Tk()
# me.geometry("400x500")
# lb1_balance=Label(me, text=f"Current Balbencae: ${acc.get_balance()}")
# lb1_balance.pack()
# l=Label(me, text="Enter amount")
# l.pack(pady=10)
# entry_amount=Entry(me, width=20)
# entry_amount.pack()
# bd=Button(me, text="Deposit", command=dep_money)
# bd.pack()
# bw=Button(me, text="Withdraw", command=dep_with)
# bw.pack()
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# class Account():
#     def __init__(self, balance=0):
#         self.balance=balance
#     def deposit(self, amount):
#         if amount>0:
#             self.balance+=amount
#             return True
#         return False
#     def withdraw(self, amount):
#         if 0<amount<=self.balance:
#             self.balance-=amount
#             return True
#         return False
#     def get_balance(self):
#         return self.balance
# acc=Account(1000)
# def dep_money():
#     try:
#         amt=float(ea.get())
#         if acc.deposit(amt):
#             messagebox.showinfo("Succes", f"Deposited{amt}")
#             new_balance()
#         else:
#             messagebox.showerror("Error", "Invalid input")
#     except ValueError:
#         messagebox.showerror("Error", "Invalid input")
# def dep_with():
#     try:
#         amt=float(ea.get())
#         if acc.withdraw(amt):
#             messagebox.showinfo("Succes", f"Withdrawn{amt}")
#             new_balance()
#         else:
#             messagebox.showerror("Error", "Invalid input")
#     except:
#         messagebox.showerror("Error", "Invalid input")
# def new_balance():
#     lab.config(text=f"current balcence: ${acc.get_balance()}")
# me=Tk()
# me.geometry("400x500")
# lab=Label(me, text=f"current balcence: ${acc.get_balance()}")
# lab.pack()
# la=Label(me, text="Enter ur amt")
# la.pack()
# ea=Entry(me)
# ea.pack()
# bd=Button(me, text="deposit", command=dep_money)
# bd.pack()
# bw=Button(me, text="withdraw", command=dep_with)
# bw.pack()
# me.mainloop()


# class Car:
#     def __init__(self):
#         pass


# from tkinter import *
# from tkinter import messagebox
# me=Tk()
# me.title("sample")
# me.geometry("400x400")
# input=StringVar()
# e=Entry(me, textvariable=input,width=10)
# e.pack()
# def delete():
#     lb.delete(ANCHOR)
# def insert():
#     ans=input.get()
#     lb.insert(END, ans)   
# l=Label(me, text="Hello Mani")
# l.pack()
# lb=Listbox(me, width=10, height=10)
# lb.insert(1,"py")
# lb.insert(2, "c")
# lb.pack()
# b=Button(me, text="delete", command=delete)
# bi=Button(me, text="insert", command=insert)
# b.pack()
# bi.pack()
# def male():
#     messagebox.showinfo("Hello", "u en male")
# def female():
#     messagebox.showinfo("Hello", "u en female")
# rm=Radiobutton(me, text="Male", value=1)
# rf=Radiobutton(me, text="Female", value=2)
# rm.pack()
# rf.pack()
# rb=Button(me, text="sumbmit", command=male)
# rb.pack()
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# var=StringVar()
# evar=StringVar()
# def inser():
#     ans=evar.get()
#     var.set(ans)
# msg=Message(me, textvariable=var, relief=RAISED)
# msg.pack()
# e=Entry(me, textvariable=evar)
# e.pack()
# b=Button(me, text="send", command=inser)
# b.pack()
# me.mainloop()


# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# l1=Label(me, text="Label1")
# l2=Label(me, text="Label2")
# l3=Label(me, text="Label3")
# l1.grid(row=1, column=2)
# l2.grid(row=3, column=4)
# l3.grid(row=4, column=5)
# me.mainloop

# from tkinter import *
# from PIL import Image, ImageTk
# me=Tk()
# me.geometry("400x400")
# image=Image.open("main/dog.jpg")
# img=ImageTk.PhotoImage(image)
# l=Label(me, image=img)
# l.pack()
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# import qrcode
# from PIL import Image, ImageTk
# def qrgen():
#     out=e.get()
#     if out.strip()=="":
#         messagebox.showerror("Input error", "ples enter txt or url:")
#         return
#     qr=qrcode.QRCode(version=1, box_size=10, border=5)
#     qr.add_data(out)
#     qr.make(fit=True)
#     img=qr.make_image(fill="blac", back_color="white")
#     img.save("qrcode.png")
#     qrim=ImageTk.PhotoImage(Image.open("qrcode.png"))
#     l.config(image=qrim)
#     l.image=qrim  
# me=Tk()
# me.geometry("400x400")
# e=Entry(me)
# e.pack()
# b=Button(me, text="ge Q code", command=qrgen)
# b.pack()
# l=Label(me)
# l.pack()
# me.mainloop()


# from tkinter import *
# from tkinter import messagebox
# import qrcode
# from PIL import Image, ImageTk
# def genq():
#     ans=e.get()
#     if ans.strip()=="":
#         messagebox.showwarning("In er", "pls en txt:")
#         return
#     qr=qrcode.QRCode(version=1, box_size=10, border=5)
#     qr.add_data(ans)
#     qr.make(fit=True)
#     img=qr.make_image(fill="black", back_color="white")
#     img.save("qrcode.png")
#     qrim=ImageTk.PhotoImage(Image.open("qrcode.png"))
#     l.config(image=qrim)
#     l.image=qrim
# me=Tk()
# me.geometry("400x400")
# e=Entry(me)
# e.pack()
# b=Button(me, text="Gen Q code", command=genq)
# b.pack()
# l=Label(me)
# l.pack()
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# class account:
#     def __init__(self, balance=0):
#         self.balance=balance
#     def dep(self, amount):
#         if amount>0:
#             self.balance+=amount
#             return True
#         return False
#     def withd(self, amount):
#         if 0<amount<=self.balance:
#             self.balance-=amount
#             return True
#         return False
#     def che_bal(self):
#         return self.balance
# acc=account(1000)
# def dep_m():
#     try:
#         amt=float(e.get())
#         if acc.dep(amt):
#             messagebox.showinfo("s", f"depsor{amt}")
#             up_b()
#         else:
#             messagebox.showerror("e", "ina")
#     except ValueError:
#             messagebox.showerror("e", "ina")
# def wi_m():
#     try:
#         amt=float(e.get())
#         if acc.withd(amt):
#             messagebox.showinfo("s", f"depsor{amt}")
#             up_b()
#         else:
#             messagebox.showerror("e", "ina")
#     except ValueError:
#             messagebox.showerror("e", "ina")
# def up_b():
#     l.config(text=f"currenf ban is: {acc.che_bal()}")
# me=Tk()
# me.geometry("400x400")
# l=Label(me, text=f"currenf ban is: {acc.che_bal()}")
# l.pack()
# el=Label(me, text="Enteru amt")
# el.pack()
# e=Entry(me)
# e.pack()
# bd=Button(me, text="Dep", command=dep_m)
# bd.pack()
# bw=Button(me, text="wit", command=wi_m)
# bw.pack()
# me.mainloop()


# from tkinter import *
# from tkinter import messagebox
# class Account:
#     def __init__(self, balance):
#         self.balance=balance
#     def deposit(self, amount):
#         if amount>0:
#             self.balance+=amount
#             return True
#         return False
#     def withdraw(self, amount):
#         if 0<amount<=self.balance:
#             self.balance-=amount
#             return True
#         return
#     def update_balance(self):
#         return self.balance
# acc=Account(1000)
# def deposit_money():
#     try:
#         amt=float(e.get())
#         if acc.deposit(amt):
#             messagebox.showinfo("Sucess", f"Depsoted amount{amt}")
#             u_balance()
#         else:
#             messagebox.showerror("error", "weddd")
#     except ValueError:
#             messagebox.showerror("error", "weddd")
# def with_money():
#     try:
#         amt=float(e.get())
#         if acc.withdraw(amt):
#             messagebox.showinfo("Sucess", f"with amount{amt}")
#             u_balance()
#         else:
#             messagebox.showerror("error", "weddd")
#     except ValueError:
#             messagebox.showerror("error", "weddd")  
# def u_balance():
#     l.config(text=f"Current balance: f{acc.update_balance()}")
# me=Tk()
# me.geometry("400x400")
# l=Label(me, text=f"Current balance: {acc.update_balance()}")
# l.pack()
# el=Label(me, text="enter ur ampunt")
# el.pack()
# e=Entry(me)
# e.pack()
# bd=Button(me, text="deposit", command=deposit_money)  
# bw=Button(me, text="withdraw", command=with_money)
# bd.pack()
# bw.pack()
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# import qrcode
# from PIL import Image, ImageTk
# def qrgen():
# 	ans=e.get()
# 	if ans.strip()=="":
# 		messagebox.showerror("Error", "Pls enter text or url:")
# 		return
# 	qr=qrcode.QRCode(version=1, box_size=10, border=5)
# 	qr.add_data(ans)
# 	qr.make(fit=True)
# 	image=qr.make_image(fill="black", back_color="white")
# 	image.save("qrcode.png")
# 	qrim=ImageTk.PhotoImage(Image.open("qrcode.png"))
# 	l.config(image=qrim)
# 	l.image=qrim
# me=Tk()
# me.geometry("400x400")
# l=Label(me, text="Enter ur txt or url:")
# l.pack()
# e=Entry(me)
# e.pack()
# b=Button(me, text="Generate QR Code", command=qrgen)
# b.pack()
# l=Label(me)
# l.pack()
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# l=Label(me, text="Hello Mani")
# l.pack()
# b=Button(me, text="Click Here", activebackground="black", activeforeground="white")
# b.pack()											
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# input=StringVar()
# e=Entry(me, textvariable=input)
# e.pack()
# def delete():
# 	l.delete(ANCHOR)
# def insert():
# 	l.insert(END, input.get())
# 	input.set("")
# l=Listbox(me, width=50, height=10)
# l.pack()
# l.insert(1, "dosai")
# l.insert(2, "idly")
# l.insert(3, "Pongal")
# bd=Button(me, text="Delete", command=delete)
# bi=Button(me, text="Insert", command=insert)
# bd.pack()
# bi.pack()
# me.mainloop()

# from tkinter import *
# me=Tk()
# me.geometry("400x400")
# menubar=Menu(me)
# file=Menu(menubar)
# file.add_command(label="cut")
# file.add_command(label="copy")
# file.add_command(label="paste")
# file.add_separator()
# file.add_command(label="redo")
# file.add_command(label="undo")
# menubar.add_cascade(label="Edit", menu=file)
# me.config(menu=menubar)
# me.mainloop()

# from tkinter import *
# from tkinter import messagebox
# me=Tk()
# def clk():
#     messagebox.showinfo("Hello", "You clicked")
# def gen():
#     messagebox.showinfo("Hello", "You clicked male")
# ak=IntVar()
# bk=IntVar()
# ck=IntVar()
# c1=Checkbutton(me, text="A", variable=ak)
# c2=Checkbutton(me, text="B", variable=bk)
# c3=Checkbutton(me, text="C", variable=ck)
# c1.pack()
# c2.pack()
# c3.pack()
# b=Button(me, text="submit", command=clk)
# b.pack()
# rd1=Radiobutton(me, text="Male", value=1, command=gen)
# rd2=Radiobutton(me, text="Female", value=0)
# rd1.pack()
# rd2.pack()
# gb=Button(me, text="submit")
# gb.pack()
# me.mainloop()

# from tkinter import *
# from PIL import Image, ImageTk
# me=Tk()
# me.geometry("400x400")
# image=Image.open("main/dog.jpg")
# img=ImageTk.PhotoImage(image)
# l=Label(me, image=img)
# l.pack()
# me.mainloop()

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def dis(self):
#         if self.salary > 50000:
#             print("Salary is greater than 50000")
#         elif self.salary < 50000:
#             print("Salary is less than 50000")
#         else:
#             print("Salary is exactly 50000")
# obj=Employee("Mani", 75000)
# obj.dis()

# class Person:
#        def hm(self):
#              print("ABC High School")
# class Teacher(Person):
#       def cl(self):
#             print("Staff")
# class Student(Person):
#         def cb(self):
#             print("student")
# obj1=Student()
# obj2=Teacher()
# obj1.hm()
# obj2.hm()

# import pymysql
# db=pymysql.connect(
#     host="localhost",
#     user="root",
#     password="root",
#     database= "school"
# )
# ms=db.cursor()
# sql="UPDATE students SET age=%s, email=%s WHERE name=%s"
# values=(32, "pr_new@gmail.com", "pran")
# try:
#       ms.ex
#       db.commit()
#     print("Data Updated Sucessfully")
# except:
#     db.rollback()
#     print("Not Udated")
# ms.close()
# db.close()


# import pymysql
# name=pymysql.connect(
#     host="localhost",
#     user="root",
#     password="root",
#     database="school"
# )
# mani=name.cursor()
# sql="UPDATE students SET age=%s, email=%s WHERE name=%s"
# values=(40, "pr_old@gmail.com", "pran")
# try:
#      mani.execute(sql, values)
#      name.commit()
#      print("Updated")
# except:
#      name.rollback()
#      print("not")
# mani.close()
# name.close()

# import pymysql
# name=pymysql.connect(
#     host="localhost",
#     user="root",
#     password="root",
#     database="school"
# )
# mani=name.cursor()
# sql="DELETE FROM students WHERE name=%s"
# values=("Yakshini")
# try:
#     mani.execute(sql, values)
#     name.commit()
#     print("SU")
# except:
#     name.rollback()
#     print("no")
# mani.close()
# name.close()

# import pymysql
# mani=pymysql.connect(
#     host="localhost",
#     user="root",
#     password="root",
#     database="hypermarket"
# )
# name=mani.cursor()
# sql="DELETE FROM fruits WHERE name=%s"
# values=("banana")
# try:
#     name.execute(sql, values)
#     mani.commit()
#     print("Yes")
# except:
#     mani.rollback()
#     print("No")
# mani.close()
# name.close()


# import turtle
# turtle.bgcolor("red")
# t=turtle.Turtle()
# t.shape("turtle")
# t.color("white")
# for n in range(300):
#       t.forward(n+5)
#       t.right(144)
# turtle.done()

# import turtle
# turtle.bgcolor("black")
# t=turtle.Turtle()
# t.shape("turtle")
# t.speed(10)
# t.color("white")
# for n in range(100):
#     t.forward(n+100)
#     t.right(n+144)   
# turtle.done()

import turtle

# turtle.bgcolor("black")
# t = turtle.Turtle()
# t.speed(0)  
# colors = ["red", "orange", "yellow", "green", "blue", "purple"]

# for i in range(360):
#     t.pencolor(colors[i % 6])   
#     t.width(i % 5 + 1)         
#     t.forward(i * 2)            
#     t.left(59)                 

# turtle.done()


# import turtle
# turtle.bgcolor("red")
# t=turtle.Turtle()
# t.shape("turtle")
# for i in range(36):
#     t.pencolor("white")
#     t.pensize(30)
#     t.width(2)
#     t.goto(-50, -50)
# turtle.done()    








        


        







