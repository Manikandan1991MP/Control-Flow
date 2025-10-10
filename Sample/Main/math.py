class stu():
    def __init__(self, father, son):
        self.father=father
        self.son=son
    def dis(self):
        print("Father Name is:", self.father,"\n", "Son Name is:", self.son)
obj=stu("Mani", "Pranav")
obj.dis()
teacher_tamil=int(input("Enter Tamil Marks:"))
teacher_english=int(input("Enter English Marks:"))
teacher_maths=int(input("Enter Maths Marks:"))
teacher_evs=int(input("Enter evs Marks:"))
teacher_sci=int(input("Enter Science Marks:"))
total=(teacher_tamil + teacher_english + teacher_maths + teacher_evs + teacher_sci)
per=(total/500)*100
if per>90 and per<100:
    print("A Grade")
elif per>80 and per<90:
    print("B Grade")
elif per>70 and per<89:
    print("C Grade")
elif per>60 and per<70:
    print("G Grade")
print(per, "Very Good")
def counseling():
    if per>90 and per<100:
        print("You are selected for Govt Engineering college")
    else:
        print("Choose any other private college as you want")
counseling()
dep = input("Enter your choice:")
has_money = True

if dep == "none":
    if has_money:
        print("Start your own business")
    else:
        print("Do nothing")
elif dep == "engineering":
    user = input("Enter your department: ")
    print("Go with Engineering department, but you should fight in future with AI")
elif dep == "medical":
    print("You go with your medical plan")
else:
    print("Invalid choice")


    
