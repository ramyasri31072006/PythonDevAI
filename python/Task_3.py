
# 3.1 --> scope puzzle pack
#Puzzle A
# x = 10
# def f():
#     print(x)
#     x = 20
# f() # UnboundLocalError
# inside f() x was treated as local variable
# print(x) trying to  read local variable before it has a val

#Puzzle B
# 

# x was changed to 10 inside f(x) which is treated as local variable 
 # which was bounded to f(x) itself.
 #  so it doesn't  remember val once it out of func
 #print() consider global val of x

 #Puzzle C
# x = "global"
# def outer():
#     x = "enclosing"
#     def inner():
#         print(x)
#     inner()
# outer() # enclosing

#inner function can remember the varaibles and funtions of
#outer funtion bocz both are in same scope

#Puzzle D

# if True:
#     z = 99
# print(z) # 99
# True always allows if to excute so z becomes 99

#3.2 -->Movie Ticket Counter
# TotalTickets = 100
# AvaliableTickets = 100
# def book(x):
#     global AvaliableTickets
#     if x <= AvaliableTickets:
#         AvaliableTickets -= x
#         print("Booked",x," seats. Remaining : ",AvaliableTickets)
#     else :
#         print("Only",AvaliableTickets," is left. Booking Cancelled")
# def cancel(x):
#     global AvaliableTickets 
#     AvaliableTickets += x
#     print("Cancelled ",x ,"Seats Remaining : ",AvaliableTickets)
# def status():
#     print(AvaliableTickets," are available out of ",TotalTickets)

# book(3)   
# book(10)  
# book(200) 
# cancel(5) 
# status()   c

# 3.3 --> Same Counter Different Variables