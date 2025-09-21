import random

user_int = int ( input ("Please enter the number")) 
for i in range (user_int):
    if i % 2 == 0:
        print ("*")
    else:
        print ("#")

print (user_int)
