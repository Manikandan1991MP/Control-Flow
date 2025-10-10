# from tkinter import *
# from tkinter import messagebox
# import turtle
# class Student:
#     def __init__(self, school,name, tamil, english, maths,science, social ):
#         self.school=school
#         self.name=name
#         self.tamil=tamil
#         self.english=english
#         self.maths=maths
#         self.science=science
#         self.social=social
#     def total(self):
#         return(self.tamil+self.english+self.maths+self.science+self.social)
#     def percentage(self):
#         return(self.total()/500)*100
#     def grade(self):
#         percent=self.percentage()
#         if percent>=90:
#             return "A"
#         elif percent>=80:
#             return "B"
#         elif percent>=70:
#             return "C"
#         elif percent>=60:
#             return "D"
#         else:
#             return "F"
# def draw_report_card(student):
    # t = turtle.Turtle()
    # t.speed(10)
    # t.pensize(3)
    # t.penup()
    # t.goto(-220, 180)
    # t.pendown()
    # t.fillcolor("white")
    # t.begin_fill()
    # for i in range(2):
    #     t.forward(440)
    #     t.right(90)
    #     t.forward(360)
    #     t.right(90)
    # t.end_fill()
    # t.penup()
    # t.goto(-220, 180)
    # t.pendown()
    # t.fillcolor("yellow")
    # t.begin_fill()
    # for _ in range(2):
    #     t.forward(440)  
    #     t.right(90)
    #     t.forward(50)   
    #     t.right(90)
    # t.end_fill()
    # t.penup()
    # t.goto(0, 140)
    # t.pendown()
    # t.write("Report Card", align="center", font=("Times New Roman", 20, "bold"))
    # t.penup()
    # t.goto(-180, 100)  
    # t.pendown()
    # t.write(f"School Name:{student.school}", font=("Times New Roman", 14, "bold"))
    # t.penup()
    # t.goto(-180,70)
    # t.pendown()
    # t.write(F"Student Name: {student.name}", font=("Times New Roman", 14, "bold"))
    # sub=["Tamil","English", "Maths", "Science", "Social"]
    # marks=(student.tamil, student.english, student.maths, student.science, student.social)
    # y=30
    # for i in range(5):
    #     t.penup()
    #     t.goto(-180, y)
    #     t.pendown()
    #     t.write(f"{sub[i]}:{marks[i]}", font=("Times New Roman", 14, "normal"))
    #     y-=30
    # t.penup()
    # t.goto(-220, -90)
    # t.pendown()
    # t.fillcolor("lightblue")
    # t.begin_fill()
    # for i in range(2):
    #     t.forward(440)
    #     t.right(90)
    #     t.forward(90)
    #     t.right(90)
    # t.end_fill()
    # t.penup()
    # t.goto(-150, -120)
    # t.pendown()    
    # t.write(F"Total:{student.total()}", font=("Times New Roman", 14, "bold"))
    # t.penup()
    # t.goto(-150, -140)
    # t.pendown()
    # t.write(f"Percentage:{student.percentage():.2f}%", font=("Times New Roman", 14, "bold"))
    # t.penup()
    # t.goto(-150, -160)
    # t.pendown()
    # t.write(f"Grade:{student.grade()}",font=("Times New Roman", 14, "bold"))
    # t.hideturtle()    
# mani=Tk()
# mani.geometry("300x220")
# mani.title("Report Card")
# def submit():
#     try:
#         school=school_entry.get()
#         name=name_entry.get()
#         tamil=int(tamil_entry.get())
#         english=int(english_entry.get())
#         maths=int(maths_entry.get())
#         science=int(science_entry.get())
#         social=int(social_entry.get())
#         st=Student(school, name, tamil, english, maths, science, social)
#         total=st.total()
#         percent=st.percentage()
#         grade=st.grade()
#         messagebox.showinfo("Report Card Submitted", "Report card will open in Turtle window!")
#         draw_report_card(st)
                               
        
#     except ValueError:
#         messagebox.showerror("Input Error", "Please enter valid numbers for marks.")


# school_label=Label(mani, text="Enter Your School Name", font=("Tims New Roman", 8, "bold"), anchor="w").grid(row=0, column=0)
# school_entry=Entry(mani)
# school_entry.grid(row=0, column=1)
# name_label=Label(mani, text="Enter Your Name", font=("Tims New Roman", 8, "bold"), anchor="w").grid(row=1, column=0)
# name_entry=Entry(mani)
# name_entry.grid(row=1, column=1)
# tamil_label=Label(mani, text="Enter Your Tamil Marks", font=("Tims New Roman", 8, "bold"), anchor="w").grid(row=2, column=0)
# tamil_entry=Entry(mani)
# tamil_entry.grid(row=2, column=1)
# english_label=Label(mani, text="Enter Your English Marks", font=("Tims New Roman", 8, "bold"), anchor="w").grid(row=3, column=0)
# english_entry=Entry(mani)
# english_entry.grid(row=3, column=1)
# maths_label=Label(mani, text="Enter Your Maths Marks", font=("Tims New Roman", 8, "bold"), anchor="w").grid(row=4, column=0)
# maths_entry=Entry(mani)
# maths_entry.grid(row=4, column=1)
# science_label=Label(mani, text="Enter Your Science Marks", font=("Tims New Roman", 8, "bold"), anchor="w").grid(row=5, column=0)
# science_entry=Entry(mani)
# science_entry.grid(row=5, column=1)
# social_label=Label(mani, text="Enter Your Social Marks", font=("Tims New Roman", 8, "bold"), anchor="w").grid(row=6, column=0)
# social_entry=Entry(mani)
# social_entry.grid(row=6, column=1)
# submitb=Button(mani, text="Submit", command=submit).grid(row=8, column=1, columnspan=2)
# mani.mainloop()



# import numpy as np
# num=np.array([[1,2,3], [4,5,6]])
# print(num[0:1,2])

# import numpy as np
# num=np.array([1,4,9,16])
# print(np.subtract(1,2))

# print(len("python"))

# import pandas as pd
# data={"Name":["bob", "mike","ron"], "Age":[25, 32,33]}
# print(pd.DataFrame(data))
# import pandas as pd
# name={"name" : ["bob", "ron", "mike"], "Age":[25, 32, 42]}
# print(pd.DataFrame(name["Age"]))

# import numpy as np
# # a=np.array([2,3])
# a=np.eye(5)
# print(a)

# import calendar
# y=2024
# m=7
# print(calendar.month(y,m))


# from tkinter import *
# from tkinter import messagebox
# import turtle
# class Student:
#     def __init__(self, school, name, tamil, english, maths, science, social):
#         self.school=school
#         self.name=name
#         self.tamil=tamil
#         self.english=english
#         self.maths=maths
#         self.science=science
#         self.social=social
#     def total(self):
#         return(self.tamil+self.english+self.maths+self.science+self.social)
#     def percentage(self):
#         percent=self.total()
#         return(percent/500)*100
#     def grade(self):
#         score=self.percentage()
#         if score>=90:
#             return "A"
#         elif score>=80:
#             return "B"
#         elif score>=70:
#             return "C"
#         elif score>=60:
#             return "D"
#         else:
#            return "F"
# def draw(st):
#     t=turtle.Turtle()
#     t.speed(10)
#     t.pensize(4)
#     t.hideturtle()
#     t.penup()
#     t.goto(100, -100)
#     t.pendown()
#     t.write(f"School Name : {st.school}")
#     turtle.done()

# def submit():
#     try:
#         school=school_entry.get()
#         name=name_entry.get()
#         tamil=int(tamil_entry.get())
#         english=int(english_entry.get())
#         maths=int(maths_entry.get())
#         science=int(science_entry.get())
#         social=int(social_entry.get())
#         st=Student(school, name, tamil, english, maths, science, social)
#         total=st.total()
#         percentage=st.percentage()
#         grade=st.grade()
#         messagebox.showinfo("Hello", "Your Report Card Will Open in Turtle Window")
#         draw(st)
#     except:
#         messagebox.showerror("Error", "Try Again")   

# mani=Tk()
# mani.title("Repoer Card")
# mani.geometry("500x500")
# scl=Label(mani, text="School Name").grid(row=0, column=0)
# school_entry=Entry(mani)
# school_entry.grid(row=0, column=1)
# nal=Label(mani, text="Enter Your Name").grid(row=1, column=0)
# name_entry=Entry(mani)
# name_entry.grid(row=1, column=1)
# tl=Label(mani, text="Enter Your Tamil Marks").grid(row=2, column=0)
# tamil_entry=Entry(mani)
# tamil_entry.grid(row=2, column=1)
# enl=Label(mani, text="Enter Your English Marks").grid(row=3, column=0)
# english_entry=Entry(mani)
# english_entry.grid(row=3, column=1)
# ml=Label(mani, text="Enter Your Maths Marks").grid(row=4, column=0)
# maths_entry=Entry(mani)
# maths_entry.grid(row=4, column=1)
# sl=Label(mani, text="Enter Your Science Marks").grid(row=5, column=0)
# science_entry=Entry(mani)
# science_entry.grid(row=5, column=1)
# ssl=Label(mani, text="Enter Your Social Marks").grid(row=6, column=0)
# social_entry=Entry(mani)
# social_entry.grid(row=6, column=1)
# ssb=Button(mani, text="Submit", command=submit, fg="white", bg="black").grid(row=7, columnspan=2, column=0)
# mani.mainloop()


from tkinter import *
from tkinter import messagebox
import turtle

class Student:
    def __init__(self, school, name, tamil, english, maths, science, social):
        self.school = school
        self.name = name
        self.tamil = tamil
        self.english = english
        self.maths = maths
        self.science = science
        self.social = social

    def total(self):
        return self.tamil + self.english + self.maths + self.science + self.social

    def percentage(self):
        return (self.total() / 500) * 100

    def grade(self):
        score = self.percentage()
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"

def draw(st: Student):
    screen = turtle.Screen()
    screen.title(f"Report Card - {st.name}")
    screen.setup(width=700, height=400)
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    x = -250
    y = 140
    step = 30

    lines = [
        f"School: {st.school}",
        f"Name:   {st.name}",
        f"Tamil:  {st.tamil}",
        f"English:{st.english}",
        f"Maths:  {st.maths}",
        f"Science:{st.science}",
        f"Social: {st.social}",
        f"Total:  {st.total()} / 500",
        f"Percentage: {st.percentage():.2f}%",
        f"Grade:  {st.grade()}"
    ]

    for line in lines:
        t.goto(x, y)
        t.write(line, font=("Arial", 14, "normal"))
        y -= step

    # Wait for user click to close turtle window
    screen.exitonclick()

def submit():
    try:
        school = school_entry.get().strip()
        name = name_entry.get().strip()
        tamil = int(tamil_entry.get())
        english = int(english_entry.get())
        maths = int(maths_entry.get())
        science = int(science_entry.get())
        social = int(social_entry.get())

        for mark in (tamil, english, maths, science, social):
            if not (0 <= mark <= 100):
                raise ValueError("Marks must be between 0 and 100")

        st = Student(school, name, tamil, english, maths, science, social)
        messagebox.showinfo("Report", "Your Report Card will open in a Turtle window.")
        draw(st)

    except ValueError as e:
        messagebox.showerror("Invalid input", f"Please enter valid integers for marks (0-100).\n{e}")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred:\n{e}")

# -------- GUI setup --------
mani = Tk()
mani.title("Report Card")
mani.geometry("420x300")

Label(mani, text="School Name:").grid(row=0, column=0, sticky=W, padx=6, pady=4)
school_entry = Entry(mani); school_entry.grid(row=0, column=1, padx=6, pady=4)

Label(mani, text="Your Name:").grid(row=1, column=0, sticky=W, padx=6, pady=4)
name_entry = Entry(mani); name_entry.grid(row=1, column=1, padx=6, pady=4)

Label(mani, text="Tamil:").grid(row=2, column=0, sticky=W, padx=6, pady=4)
tamil_entry = Entry(mani); tamil_entry.grid(row=2, column=1, padx=6, pady=4)

Label(mani, text="English:").grid(row=3, column=0, sticky=W, padx=6, pady=4)
english_entry = Entry(mani); english_entry.grid(row=3, column=1, padx=6, pady=4)

Label(mani, text="Maths:").grid(row=4, column=0, sticky=W, padx=6, pady=4)
maths_entry = Entry(mani); maths_entry.grid(row=4, column=1, padx=6, pady=4)

Label(mani, text="Science:").grid(row=5, column=0, sticky=W, padx=6, pady=4)
science_entry = Entry(mani); science_entry.grid(row=5, column=1, padx=6, pady=4)

Label(mani, text="Social:").grid(row=6, column=0, sticky=W, padx=6, pady=4)
social_entry = Entry(mani); social_entry.grid(row=6, column=1, padx=6, pady=4)

btn_submit = Button(mani, text="Submit", command=submit, fg="white", bg="black")
btn_submit.grid(row=7, column=0, columnspan=2, pady=10)

mani.mainloop()