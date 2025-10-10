# from tkinter import *
# import turtle
# from tkinter import messagebox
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
#             return "F"
# def draw_report_card(student):
#     t=turtle.Turtle()
#     t.speed(10)
#     t.pensize(3)
#     t.hideturtle()

#     t.penup()
#     t.goto(-100, 80)
#     t.pendown()
#     t.write(f"School Name: {student.school}", font=("Time New Roman", 16, "bold"))
#     turtle.done()    
# mani=Tk()
# mani.title("Reoprt Card")
# mani.geometry("250x240")
# def student():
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
#         messagebox.showinfo("Hello", "Your Rank Report Open in Turtle Window")
#         draw_report_card(st)

#     except ValueError:
#         messagebox.showerror("Invalid", "Error")

# scl=Label(mani, text="Enter Your School Name").grid(row=0, column=0)
# school_entry=Entry(mani)
# school_entry.grid(row=0, column=1)
# nal=Label(mani, text="Enter Your Name").grid(row=1, column=0)
# name_entry=Entry(mani)
# name_entry.grid(row=1, column=1)
# tal=Label(mani, text="Enter Your Tamil Marks"). grid(row=2, column=0)
# tamil_entry=Entry(mani)
# tamil_entry.grid(row=2, column=1)
# enl=Label(mani, text="Enter Your English Marks").grid(row=3, column=0)
# english_entry=Entry(mani)
# english_entry.grid(row=3, column=1)
# ml=Label(mani, text="Enter Your Maths Marks").grid(row=4, column=0)
# maths_entry=Entry(mani)
# maths_entry.grid(row=4, column=1)
# sl=Label(mani, text="Enter Your Science Manrks").grid(row=5, column=0)
# science_entry=Entry(mani)
# science_entry.grid(row=5, column=1)
# ssl=Label(mani, text="Enter Your Social Marks").grid(row=6, column=0)
# social_entry=Entry(mani)
# social_entry.grid(row=6, column=1)
# sub=Button(mani, text="Submit", command=student).grid(row=8, column=1)
# mani.mainloop()

from tkinter import *
from tkinter import messagebox
import turtle
class Student:
    def __init__(self, school, name, tamil, english, maths):
        self.school=school
        self.name=name
        self.tamil=tamil
        self.english=english
        self.maths=maths
    def total(self):
        return(self.tamil+self.english+self.maths)
    def percentage(self):
        percent=self.total()
        return(percent/500)*500
    def grade(self):
        score=self.percentage()
        if score>=90:
            return "A"
        elif score>=80:
            return "B"
        elif score>=70:
            return "C"
        elif score>=60:
            return "D"
        else:
            return "F"
def draw(submit):
    t=turtle.Turtle()
    t.speed(5)
    t.pensize(3)
    t.hideturtle()
    t.penup()
    t.goto(-100, 80)
    t.pendown()
    t.write(f"School Name: {submit.school}", font=("Time New Roman", 16, "bold"))
    turtle.done() 

def submit():
    try:
        school=school_entry.get()
        name=name_entry.get()
        tamil=int(tamil_entry.get())
        english=int(english_entry.get())
        maths=int(maths_entry.get())
        st=Student(school, name, tamil, english, maths)
        tota=st.total()
        percentage=st.percentage()
        grade=st.grade()
        messagebox.showinfo("Hello", "Ur Report open in Turtle window")
        draw(st)
    except ValueError:
        messagebox.showerror("Invalid", "Error")
mani=Tk()
mani.title("Report Card")
cl=Label(mani, text="Enter Your School Name").grid(row=0, column=0)
school_entry=Entry(mani)
school_entry.grid(row=0, column=1)
nal=Label(mani, text="Enter Your Name").grid(row=1, column=0)
name_entry=Entry(mani)
name_entry.grid(row=1, column=1)
tal=Label(mani, text="Enter Your Tamil Marks"). grid(row=2, column=0)
tamil_entry=Entry(mani)
tamil_entry.grid(row=2, column=1)
enl=Label(mani, text="Enter Your English Marks").grid(row=3, column=0)
english_entry=Entry(mani)
english_entry.grid(row=3, column=1)
ml=Label(mani, text="Enter Your Maths Marks").grid(row=4, column=0)
maths_entry=Entry(mani)
maths_entry.grid(row=4, column=1)
but=Button(mani, text="submit", command=submit).grid(row=8, column=1)
mani.mainloop()
    
        