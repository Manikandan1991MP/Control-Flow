# list=[1,2]
# if len(list)==0:
#     print("stack is empty")
# else:
#     print("In list")

# student={
#         "Mani": 98,
#         "kevin": 90,
#         "Mark":89,
# }
# for names, marks in student.items():
#     print("name:", names, "marks:", marks)

# set1={1,2,3}
# set2={3,4,5}
# print(set1.symmetric_difference(set2))

# try:
#     int("abc")
# except ZeroDivisionError:
#     print("Value is not correct")
# else:
#     print("Vale Error")

# # print(bool("abc"))
# fruits = {"apple", "banana", "cherry"}
# more_fruits = ["orange", "mango", "grapes"]
# fruits.update(more_fruits)
# print(fruits)
# def squ(n):
#     return n**2
# num=[1,2,3,4,5]
# result=list(map(squ, num))
# print(result)
# x,y=20,6
# print(x//y)
# cook your dish here
# num=int(input("Enter yor number:"))
# if num>0:
#     print("Passitive")
# elif num==0:
#     print("Zero")
# elif num<0:
#     print("Negative")
# for i in range(1,5):
#     print(f"{i} - {i*i}")

n=int(input("Enter Your Number:"))
for i in range(1,12):
    result=n*i
    if result%3==0 and result%5==0:
        output="Multiple of 3 and 5"
    elif result%3==0:
        output="Mutliple of 3"
    elif result%5==0:
        output="Multiple of 5"
    else:
        output="None"
    print(f"{n}  {"x"}  {i} = {result} - {output}")

# sen=input("Enter your sentence:")
# words=sen.split()
# for word in words:
#     if len(word)%2==0:
#         result="Even"
#     else:
#         result="Add"
#     print(f"{word}:{result}")
        
# num=list(map(int, input("Enter your Numbers sepearted by:") .split()))
# greater_than_10 = [i for i in num if i > 10]
# divisible_by_5 = [i for i  in num if i % 5 == 0]
# print(f"Numbers greater than 10: {greater_than_10}")
# print(f"Numbers divisible by 5: {divisible_by_5}")

# use=input("Enter your numbers separated by space:")
# numbers=[]
# for items in use.split():
#     try:
#         num=int(items)
#         numbers.append(num)
#     except ValueError:
#         pass
# gra_10=[num for num in numbers if num>10]
# div_5=[num for num in numbers if num%5==0]
# print(f"valid numbers: {numbers}")
# print(f"grater than 10: {gra_10}")
# print(f"Divided by 5: {div_5}")

# user=input("Enter Your Sentence:")
# vowels="aeiouAEIOU"
# count=0
# v_count=0
# for i in user.casefold():
#     if i in vowels:
#         v_count+=1
#         if i =="a":
#             count+=1
#             if i=="e":
#                 count+=1   
#                 if i=="i":
#                     count+=1
# print("Toatl vovels count is:", v_count)
# print("a count is:", count, "e is:", count, "i count is:", count)

# class mani:
#     def act(self):
#         print("I can walk")
# class pran:
#     def act(self):
#         print("I can run")
# obj=mani()
# obj1=pran()
# obj.act()
# obj1.act()
            
# class bike:
#     def wheler(self):
#         print("Two Wheler")
# class car:
#     def wheler(self):
#         print("Four Wheeler")
# obj=bike()
# obj1=car()
# obj.wheler()
# obj1.wheler()

# class stu:
#     def __init__ (self, name, marks):
#         self._name=name
#         self.marks=marks
#     def dis(self):
#         print(f"Student name:", self._name, "Student marks:", self.marks)
# obj=stu("mani", 85)
# print(obj.__name)


# class mani:
#     def spl(self):
#         print("Home")
# class pran(mani):
#     def cls(self):
#        print("Care")
# obj=pran()
# obj.cls()
# obj.spl()

# class dad:
#     def sav(self):
#         print("Dad Savings")
# class mother:
#     def acc(self):
#         print("Mother Savings")
# class son(dad, mother):
#     pass
# obj=son()
# obj.sav()
# obj.acc()

# class grand:
#     def ceo(self):
#         print("Shareholder1")
# class pare(grand):
#     def hold(self):
#         print("Shareholder2")
# class son(grand):
#     def pos(self):
#         print("Shareholder3")
# obj1=son()
# obj2=pare()
# obj1.ceo()
# obj2.ceo()




