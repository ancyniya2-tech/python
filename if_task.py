#Take three inputs from a user, separately. Print the largest of the numbers.
    #Hint: Determine what type of data is taken in as input.
from tkinter import Variable


num1 = (input('Enter first number: '))
num2 = (input('Enter second number: '))
num3 = (input('Enter third number: '))

num1 = int(num1)
num2 = int(num2)
num3 = int(num3)

if num1 >= num2 and num1 >= num3:
    print(num1)
elif num2 >= num1 and num2 >= num3:
    print( num2)
else:
    print(num3)

#2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”,if the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”
temperature = (input("Enter the temperature: "))
temperature = float(temperature)
if temperature >= 30:
    print("The temperature is too high")
elif temperature >= 15:
    print("Normal temperature")
else:
    print("Cold temperature")

#3.	Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
#and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print "Conditions not met"

x=(input("Enter a value for x: "))
x=int(x)
y=(input("Enter a value for y: "))
y=int(y)
if x>= 10 and x<=20 and y>100:
    print("Conditions met")
else:
    print("Conditions not met")

#4. Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access   granted", otherwise print "Access denied"
password = input("Enter the password: ")
correct_password = "secret123"
if password == correct_password:
    print("Access granted")
else:
    print("Access denied")
    
    #5. Write a Python program that checks if a variable student_score is greater than 90. If true, check if the attendance is greater than 80. If both conditions are true, print "Excellent student", otherwise print "Good score, but attendance needs improvement"
score=input("Enter the student score: ")
attendance=input("Enter the attendance percentage: ")
score=int(score)
attendance=int(attendance)
if score > 90:    
    if attendance > 80:
            print("Excellent student")
else:
            print("Good score, but attendance needs improvement")
#examples of nested if statements


num1 = (input('Enter first number: '))
num2 = (input('Enter second number: '))
num3 = (input('Enter third number: '))
num4=(input('Enter fourth number: '))

num1 = int(num1)
num2 = int(num2)   
num3 = int(num3)
num4 = int(num4)

if num1 >= num2 and num1 >= num3 and num1>=num4:
    print(num1) 
if num2 >= num1 and num2 >= num3 and num2>=num4:
    print(num2)

if num3 >= num1 and num3 >= num2 and num3>=num4:
    print(num3)
if num4 >= num1 and num4 >= num2 and num4>=num3:
    print(num4)

Password = input("Enter the password: ")
correct_password = "secret123"
Email= input("Enter the email: ")
correct_email = "Admin@gmail.com"

if Password == correct_password and Email == correct_email:
    print("Access granted")
else:
    print("Access denied")