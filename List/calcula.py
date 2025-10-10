# # from tkinter import *
# # import turtle
# # from tkinter import messagebox

# # class Student:
# #     def __init__(self, name, school, tamil, english, maths, science, social):
# #         self.name=name
# #         self.school = school
# #         self.tamil = tamil
# #         self.english = english
# #         self.maths = maths
# #         self.science = science
# #         self.social = social
# #     def total(self):
# #         total_marks=self.tamil + self.english + self.maths + self.science + self.social
# #         if (self.tamil<35 or self.english<35 or self.maths<35 or self.science<35 or self.social<35):
# #             return("Fail")
# #         return total_marks
# #     def percentage(self):
# #         total = self.total()
# #         if total == "Fail":
# #             return 0
# #         return(self.total()/500)*100
# #     def grade(self):
# #         if (self.tamil < 35 or self.english < 35 or self.maths < 35 or 
# #         self.science < 35 or self.social < 35):
# #             return "Fail"    
# #         percent = self.percentage()
# #         if percent >= 90:
# #             return"A"
# #         elif percent >= 80:
# #             return"B"
# #         elif percent >= 70:
# #             return"C"
# #         elif percent >= 60:
# #             return"D"
# #         else:
# #             return"F"
# # details=Tk()
# # details.geometry("500x500")
# # details.title("Student Repoer Card")
# # def submit():
# #     try:
# #         name = name_entry.get()
# #         school = entry_school.get()
# #         tamil = int(entry_tamil.get())
# #         english = int(entry_english.get())
# #         maths = int(entry_maths.get())
# #         science = int(entry_science.get())
# #         social = int(entry_social.get())
# #         student = Student(name, school, tamil, english, maths, science, social)
        
# #         total_marks = student.total()
# #         percent = student.percentage()
# #         grade = student.grade()

# #         messagebox.showinfo(
# #             "Report Card",
# #             f"School: {school}\n"
# #             f"Student: {name}\n"
# #             f"Total Marks: {total_marks}\n"
# #             f"Percentage: {round(percent,2)}%\n"
# #             f"Grade: {grade}"
# #         )

# #     except ValueError:
# #         messagebox.showerror("Input Error", "Please enter valid numbers for marks.")
# # schoollabel=Label(details, text="School Name").grid(row=0, column=0)
# # entry_school=Entry(details)
# # entry_school.grid(row=0, column=1)
# # studenlabel=Label(details, text="Your Name").grid(row=1, column=0)
# # name_entry=Entry(details)
# # name_entry.grid(row=1, column=1)
# # tamill=Label(details, text="Enter Y")
# # Label(details, text="Tamil Marks").grid(row=2, column=0)
# # entry_tamil =Entry(details)
# # entry_tamil.grid(row=2, column=1)
# # el=Label(details, text="English Marks").grid(row=3, column=0)
# # entry_english = Entry(details)
# # entry_english.grid(row=3, column=1)
# # ml=Label(details, text="Maths Marks").grid(row=4, column=0)
# # entry_maths = Entry(details)
# # entry_maths.grid(row=4, column=1)
# # sl=Label(details, text="Science Marks").grid(row=5, column=0)
# # entry_science = Entry(details)
# # entry_science.grid(row=5, column=1)
# # sl=Label(details, text="Social Science Marks").grid(row=6, column=0)
# # entry_social = Entry(details)
# # entry_social.grid(row=6, column=1)
# # fib=Button(details, text="Submit", command=submit)
# # fib.grid(row=9, column=0, columnspan=2)
# # details.mainloop()
# import turtle

# def draw_report_card(student):
#     t = turtle.Turtle()
#     t.speed(10)
#     t.pensize(5)
#     t.penup()
#     t.goto(-100, 100)  
#     t.pendown()
#     t.write("School Name")
#     t.hideturtle()
#     t.penup()
#     t.goto(-200, 200)  
#     t.pendown()
#     t.write("Sudent Name")
#     t.hideturtle()
# draw_report_card("a")
# turtle.done()

import num
