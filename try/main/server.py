# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, '127.0.0.1'
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("welocme",(con, addr))
# data=con.recv(1000)
# data=loads(data)
# print("server is:", data)
# x.close()

# import socket
# x=socket.socket()
# port, host=5000, "127.6.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("Hi Mani:", (con, addr))
# x.close()

# import socket
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("Hell Everyone:", (con, addr))
# x.close()

# import socket
# income=socket.socket()
# port, host=5000, "127.1.1.1"
# income.bind((host, port))
# income.listen(5)
# con, addr=income.accept()
# print("Hi Mani How are You:", (con, addr))
# income.close()


# import socket
# from pickle import dumps, loads
# input=socket.socket()
# port, host=5000, "127.1.1.1"
# input.bind((host, port))
# input.listen(5)
# con, addr=input.accept()
# print("He Mani How are You", (con, addr))
# data=con.recv(1000)
# # data=loads(data)
# print("this is the client:", data)
# input.close()

# import socket
# from pickle import dumps, loads

# def rec_from_client():
#     global con, connected
#     while(connected):
#         data=con.recv(1024)
#         print("Received from client", loads(data))
# x=socket.socket()
# port, host=5000, "127.0.0.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# connected=True
# rec_from_client()
# x.close()


# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("Hi I'm Mani:")
# data=con.recv(1000)
# data=loads(data)
# print("How are You", data)
# x.close()

# import socket
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("This server")
# data=con.recv(1000)
# print("This is Bytes data", data)
# x.close()


# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("This is server side")
# data=con.recv(1000)
# data=loads(data)
# print("Bytes data", data)
# x.close()


# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("Connected client", (con, addr))
# data=con.recv(1000)
# data=loads(data)
# print("Cleint sent data", data)
# x.close()

# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("Client connected", (con, addr))
# data=con.recv(1000)
# data=loads(data)
# print("Client send data", data)
# x.close()

# import socket
# from pickle import dumps, loads
# def rec():
#     global con, connected
#     while(connected):
#         data=con.recv(1024)
#         print("Received fro  client", loads(data))
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# connected=True
# rec
# x.close()

# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(2)
# client=[]
# i=0
# while i<2:
#     con, addr=x.accept()
#     client.append((con,addr))
#     print("client connected:", addr)
#     i+=1
# connected=True
# i=0
# while True:
#     i+=1
#     con, addr=client[i%2]
#     con.sendall(dumps("1"))
#     data=con.recv(1024)
#     data=loads(data)
#     print("Receiving Data", (i%2), data)

# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host, port))
# x.listen(5)
# con, addr=x.accept()
# print("Hi Mani")
# data=con.recv(1000)
# data=loads(data)
# print("HI", data)
# x.close()


# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.bind((host,port))
# x.listen(5)
# con,addr=x.accept()
# print("Hello mani", (con, addr))
# data=con.recv(1024)
# data=loads(data)
# print("clien data:", data)
# x.close()

# import tkinter as tk
# from tkinter import messagebox

# class Student:
#     def __init__(self, name, school, tamil, english, maths, science, social):
#         self.name = name
#         self.school = school
#         self.tamil = tamil
#         self.english = english
#         self.maths = maths
#         self.science = science
#         self.social = social

#     def totalmarks(self):
#         return self.tamil + self.english + self.maths + self.science + self.social

#     def percentage(self):
#         return (self.totalmarks() / 500) * 100

#     def grade(self):
#         percent = self.percentage()
#         if percent >= 90:
#             return "A"
#         elif percent >= 80:
#             return "B"
#         elif percent >= 70:
#             return "C"
#         elif percent >= 60:
#             return "D"
#         else:
#             return "F"

# # Tkinter GUI
# def submit():
#     try:
#         name = entry_name.get()
#         school = entry_school.get()
#         tamil = int(entry_tamil.get())
#         english = int(entry_english.get())
#         maths = int(entry_maths.get())
#         science = int(entry_science.get())
#         social = int(entry_social.get())

#         student = Student(name, school, tamil, english, maths, science, social)

#         report = f"""--- STUDENT REPORT CARD ---
# School Name: {student.school}
# Student Name: {student.name}
# Total Marks: {student.totalmarks()}
# Percentage: {round(student.percentage(), 2)}%
# Grade: {student.grade()}
# """
#         messagebox.showinfo("Report Card", report)
#     except ValueError:
#         messagebox.showerror("Input Error", "Please enter valid numbers for marks.")

# # Create main window
# root = tk.Tk()
# root.title("Student Report Card")

# # Labels and Entries
# tk.Label(root, text="School Name").grid(row=0, column=0)
# entry_school = tk.Entry(root)
# entry_school.grid(row=0, column=1)

# tk.Label(root, text="Student Name").grid(row=1, column=0)
# entry_name = tk.Entry(root)
# entry_name.grid(row=1, column=1)

# tk.Label(root, text="Tamil Marks").grid(row=2, column=0)
# entry_tamil = tk.Entry(root)
# entry_tamil.grid(row=2, column=1)

# tk.Label(root, text="English Marks").grid(row=3, column=0)
# entry_english = tk.Entry(root)
# entry_english.grid(row=3, column=1)

# tk.Label(root, text="Maths Marks").grid(row=4, column=0)
# entry_maths = tk.Entry(root)
# entry_maths.grid(row=4, column=1)

# tk.Label(root, text="Science Marks").grid(row=5, column=0)
# entry_science = tk.Entry(root)
# entry_science.grid(row=5, column=1)

# tk.Label(root, text="Social Science Marks").grid(row=6, column=0)
# entry_social = tk.Entry(root)
# entry_social.grid(row=6, column=1)

# # Submit button
# tk.Button(root, text="Submit", command=submit).grid(row=7, column=0, columnspan=2, pady=10)

# root.mainloop()

import tkinter as tk
from tkinter import messagebox
import turtle

class Student:
    def __init__(self, name, school, tamil, english, maths, science, social):
        self.name = name
        self.school = school
        self.tamil = tamil
        self.english = english
        self.maths = maths
        self.science = science
        self.social = social

    def totalmarks(self):
        return self.tamil + self.english + self.maths + self.science + self.social

    def percentage(self):
        return (self.totalmarks() / 500) * 100

    def grade(self):
        percent = self.percentage()
        if percent >= 90:
            return "A"
        elif percent >= 80:
            return "B"
        elif percent >= 70:
            return "C"
        elif percent >= 60:
            return "D"
        else:
            return "F"

def draw_report_card(student):
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    
    # Draw outer rectangle
    t.penup()
    t.goto(-200, 150)
    t.pendown()
    t.pensize(3)
    for _ in range(2):
        t.forward(400)
        t.right(90)
        t.forward(300)
        t.right(90)
    
    # Header
    t.penup()
    t.goto(0, 120)
    t.write("STUDENT REPORT CARD", align="center", font=("Arial", 18, "bold"))
    
    # School & Name
    t.goto(-180, 80)
    t.write(f"School: {student.school}", font=("Arial", 12, "normal"))
    t.goto(-180, 60)
    t.write(f"Name: {student.name}", font=("Arial", 12, "normal"))
    
    # Marks
    y = 30
    subjects = ["Tamil", "English", "Maths", "Science", "Social Science"]
    marks = [student.tamil, student.english, student.maths, student.science, student.social]
    
    for i in range(5):
        t.goto(-180, y)
        t.write(f"{subjects[i]}: {marks[i]}", font=("Arial", 12, "normal"))
        y -= 20
    
    # Total, Percentage, Grade
    t.goto(-180, y - 10)
    t.write(f"Total Marks: {student.totalmarks()}", font=("Arial", 12, "bold"))
    t.goto(-180, y - 30)
    t.write(f"Percentage: {round(student.percentage(), 2)}%", font=("Arial", 12, "bold"))
    t.goto(-180, y - 50)
    t.write(f"Grade: {student.grade()}", font=("Arial", 12, "bold"))
    
    turtle.done()

# Tkinter GUI
def submit():
    try:
        name = entry_name.get()
        school = entry_school.get()
        tamil = int(entry_tamil.get())
        english = int(entry_english.get())
        maths = int(entry_maths.get())
        science = int(entry_science.get())
        social = int(entry_social.get())

        student = Student(name, school, tamil, english, maths, science, social)
        
        # Optionally show message box
        messagebox.showinfo("Report Card Submitted", "Report card will open in Turtle window!")
        
        draw_report_card(student)
        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for marks.")

# Tkinter GUI layout
root = tk.Tk()
root.title("Student Report Card")

tk.Label(root, text="School Name").grid(row=0, column=0)
entry_school = tk.Entry(root)
entry_school.grid(row=0, column=1)

tk.Label(root, text="Student Name").grid(row=1, column=0)
entry_name = tk.Entry(root)
entry_name.grid(row=1, column=1)

tk.Label(root, text="Tamil Marks").grid(row=2, column=0)
entry_tamil = tk.Entry(root)
entry_tamil.grid(row=2, column=1)

tk.Label(root, text="English Marks").grid(row=3, column=0)
entry_english = tk.Entry(root)
entry_english.grid(row=3, column=1)

tk.Label(root, text="Maths Marks").grid(row=4, column=0)
entry_maths = tk.Entry(root)
entry_maths.grid(row=4, column=1)

tk.Label(root, text="Science Marks").grid(row=5, column=0)
entry_science = tk.Entry(root)
entry_science.grid(row=5, column=1)

tk.Label(root, text="Social Science Marks").grid(row=6, column=0)
entry_social = tk.Entry(root)
entry_social.grid(row=6, column=1)

tk.Button(root, text="Submit", command=submit).grid(row=7, column=0, columnspan=2, pady=10)

root.mainloop()
