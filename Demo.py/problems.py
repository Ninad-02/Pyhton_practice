# # 1 Variables and Data Types Intermediate.
# # Write a Python program to accept two numbers and display their sum, difference, multiplication and division.
# a=int(input("Enter number :"))
# b=int(input("Enter number :"))
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)


# #2.Type Casting Intermediate 
# # Write a Python program to accept a number as a string, convert it into an integer and calculate its square.
# a = input("enter a number :")
# a1= int(a)
# print(type(a1),int(a1)**2)



# #3 Input and Output Intermediate.
# # Write a Python program to accept student name, age and marks and display them using an f-string.
# name = input("Enter student name :")
# age = int(input("Enter age :"))
# marks = float(input("Enter marks :"))
# print(f"My name is {name}, I am {age} old & I scored {marks}%")


#4 Operators Intermediate 
# Write a Python program to calculate the total bill after applying a 10% discount on the purchase amount.
# amount = 1000
# final = amount-((amount)*10/100) 
# print("Total bill :",final)


#5 Conditional Statements Intermediate.
# Write a Python program to accept three numbers and find the largest number using if-elif-else.
# a = int(input("Enter number1 :"))
# b = int(input("Enter number2 :"))
# c = int(input("Enter number3 :"))

# if (a>=b) and (a>=c):
#     largest = a
# elif (b>=a)and (b>=c):
#     largest = b
# else:
#     largest = c
# print("Largest number is :",largest)


#6 Conditional Statements Intermediate.
#Write a Python program to check whether a given year is a leap year or not.
# year = int(input("Enter year :"))
# if year%4 == 0 :
#     print(year,"is a leap year")
# else:
#     print("Not a leap year")



#7 Conditional Statements Intermediate.
#Write a Python program to create a simple calculator using if-elif-else.


#8 For Loop Intermediate Write a Python program to print all prime numbers between 1 and 100.
# a = (1,101)
# b = 0
# for i in a:



#9 For Loop Intermediate.
# Write a Python program to calculate the factorial of a given number using a for loop.
# a = int(input("enter number :"))
# fact = 1
# for i in range(1,a+1):
#     fact = fact*i
# print(fact)


#10 While Loop Intermediate Write a Python program to reverse a given number using a while loop.
# num = int(input("Enter number: "))
# reverse = 0
# while num > 0:
#     digit = num%10
#     reverse= reverse*10+digit
#     num = num//10
# print(reverse)


#11 While Loop Intermediate Write a Python program to check whether a given number is a palindrome.
a = int(input('enter number :'))
original = a
reverse =0
while a > 0:
    digit = a%10
    reverse= reverse*10+digit
    a = a//10
if original == reverse:
    print("number is Palindrome")
else:
    print("num is not Palindrome")



