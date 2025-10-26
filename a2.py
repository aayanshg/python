#!/bin/python3#   
print ("let us solve your problem ")
print("choose action 1 for sum")
print("choose action 2 for multiply")
print("choose action 3 for substract")
print("choose action 4 for divide")
action = int(input("Enter your action"))
num1 = int(input("enter a number"))
num2 = int(input("enter a second number"))

if action == 1:
  print (num1 + num2)
if action == 2:
 print (num1 * num2)
if action == 3:
  print (num1 - num2)
if action == 4:
  print (num1/num2)
