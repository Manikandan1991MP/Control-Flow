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
#     x.sendall(dumps(" I am 25yrs old"))
# wait()