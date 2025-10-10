# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, '127.0.0.1'
# x.connect((host, port))
# data=dumps("this is clinet :")
# x.sendall(data)

# import socket
# x=socket.socket()
# port, host=5000, "127.6.1.1"
# x.connect((host, port))


# # import socket
# # x=socket.socket()
# # port, host=5000, "127.1.1.1"
# # x.connect((host, port))

# import socket
# income=socket.socket()
# port, host=5000, "127.1.1.1"
# income.connect((host, port))

# import socket
# from pickle import dumps, load
# input=socket.socket()
# port, host=5000, "127.1.1.1"
# input.connect((host, port))
# input.sendall(b"this is mani")

# class Calculator:
#     def add(self, *args):
#         return
# cal=Calculator(4+4.5)
# cal.add()

# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.0.0.1"
# x.connect((host, port))
# ch="1"
# while(ch!="#"):
#     print("Enter data to send")
#     data=input()
#     x.sendall(dumps(data))

# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.connect((host, port))
# data=dumps("This is Called")
# x.sendall(data)


# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.connect((host, port))
# data=dumps("THis is cute")
# x.sendall(data)

# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.connect((host, port))
# data=dumps([x for x in "Helloword"])
# x.sendall(data)


# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.connect((host, port))
# data=dumps([x for x in "Helloworld"])
# x.sendall(data)


# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.connect((host, port))
# ch="1"
# while(ch!="#"):
#     print("Enter Your Data")
#     data=input()
#     x.sendall(dumps(data))

# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.connect((host, port))
# ch=1
# data=None
# connected=True
# def wait():
#     global x, data
#     while(connected):
#         data=x.recv(1024)
#         data=loads(data)
#         if data=="1":
#             sendmsg()
# def sendmsg():
#     global x
#     x.sendall(dumps(" I am Mani"))
# wait()

# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.connect((host, port))
# data=dumps("THus is python")
# x.sendall(data)


# import socket
# from pickle import dumps, loads
# x=socket.socket()
# port, host=5000, "127.1.1.1"
# x.connect((host, port))
# data=dumps([x for x in "maniwelcome"])
# x.sendall(data)


# import random
# print("Welcome to num game")
# num=random.randint(1,10)
# attempts=0
# while True:
#     ans=int(input("Enter ur number between 1 to 10:"))
#     attempts+=1
#     if ans<num:
#         print("too low, try again")
#     elif ans>num:
#         print("to high try again")
#     else:
#         print(f"correct!, u enter the number is {num},attempts {attempts}")
#         break


# import json
# js={"name": "mani", "age": 26, "city": "CBE"}
# jsr=json.dumps(js)
# print(jsr)
# pd=json.loads(jsr)
# print(pd["age"])

# import os

# os.mkdir()

# import sys
# print(sys.version)
# print(sys.platform)
# print(sys.argv)

# import datetime
# now=datetime.datetime.now()
# print("Current d&t is", now)
# fu=now+datetime.timedelta(days=10)
# print("future datat:", fu)

# import os
# os.mkdir("rose")
# print("d")
# os.rmdir("rose")
# print("dele")


# import random
# num=random.randint(1,3)
# attempts=0
# while True:
#     ans=int(input("Enter ur number:"))
#     attempts+=1
#     if ans>num:
#         print("high")
#     elif ans<num:
#         print("low")
#     else:
#         print(f"correct {num}, attempts is {attempts}")
#         break


# import random
# choices=["rock", "pepper", "scissors"]
# print("Welcome to the Game")
# while True:
#     user=input("Enter rock, pepper or scissors (or quit to exit):").lower()
#     if user=="quit":
#         print("Thamks fr plating")
#         break
#     if user not in choices:
#         print("Invalid")
#         continue
#     com=random.choice(choices)
#     print(f"com choose{com}")
#     if user==com:
#         print("tie")
#     elif (user=="rock" and com=="scissors") or  (user=="scissors" and com=="pepper") or (user=="pepper" and com=="rock"):
#         print("win")
#     else:
#         print("try")


# import random
# choices=["rock", "paper", "scissors"]
# print("Welcome to game!....")

# while True:
#     user=input("Enter rock, paper, scissors or exit:").lower()
#     print("U entered", user)
#     if user=="exit":
#         print("Thanks for playing")
#         break
#     if user not in choices:
#         print("Invalid Try again...!")
#         continue
#     computer=random.choice(choices)
#     print(f"Computer Choose {computer}")
#     if user==computer:
#         print("Tie")
#     elif (user=="rock" and computer=="scissors") or (user=="scissors" and computer=="paper") or (user=="paper" and computer=="rock"):
#         print("U win")
#     else:
#         print("computer wins")

# import os
# # print(os.getcwd())
# # os.mkdir("ring")
# prin
# t(os.listdir())

# import sys
# print (sys.version)
# print(sys.platform)
# print(sys.argv)

# import datetime
# now=datetime.datetime.now()

# import json
# from pickle import loads, dumps
# jr={"name": "Mani", "Age": 25}
# jsr=dumps(jr)
# pydata=loads(jsr)
# print(pydata["Age"])


# import json, datetime, os
# mani=os.listdir()
# report={"timestamp": str(datetime.datetime.now().isocalendar()), "files": mani}

# with open("new.json", "w") as f:
#     json.dump(report, f)

# print("success")

school_name=input("Enter Your School Name:")
student_name=input("Enter Your Name:")
class Totalmarks():
    def __init__(self):
        self.tamil=int(input("Enter Your Tamil Marks:"))
        self.english=int(input("Enter Your English Marks:"))
        self.maths=int(input("Enter Your Maths Marks:"))
        self.science=int(input("Enter Your Sciemce Marks:"))
        self.social_science=int(input("Enter Your Social Science Marks:"))
    def totalmarks(self):
        total=self.tamil+self.english+self.maths+self.science+self.social_science
        return total
    def percentage(self):
        total = self.totalmarks()
        percent = (total / 500) * 100
        return percent
    def grade(self):
        percent=self.percentage()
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
student1=Totalmarks()
total = student1.totalmarks()
percent = student1.percentage()
grade = student1.grade()
print("\n--- STUDENT REPORT CARD ---")
print("School Name:", school_name)
print("Student Name:", student_name)
print("Total Marks:", total)
print("Percentage:", round(percent, 2), "%")
print("Grade:", grade)


