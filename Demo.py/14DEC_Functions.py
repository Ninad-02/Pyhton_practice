# def add(a,b):
#     print(a+b)

# add(25,3)
# add(5,5)
# add(10,20)


# def diff(a,b):
#     print(a-b)

# diff(10,5)
# diff(50,20)
# diff(20,10)


# def mul(a,b):
#     print(a*b)

# mul(5,5)
# mul(10,2)
# mul(2,2)




# # practice questions --------------------------------------------------------------------

# #1.write function to print "Hello Students"
# def greet():
#     print("Hello students")
# greet()


# #2.write function to print your name
# def name():
#     print("Ninad")
# name()



# #3.write function to add 2 numbers 
# def add (a,b):
#     return(a+b)
# print(add(5,5))



# #4.write function to substract 2 numbers
# def sub(a,b):
#     return(a-b)
# print(sub(14,7))



# #5.write function to multiply 2 numbers 
# def mul(a,b):
#     return(a*b)
# print(mul(10,2))


# #6.write function to find square of number 
# def square(a):
#     return(a*a)
# print(square(5))



# #7.write function to check number is even or odd.
# def check (a):
#     return("Even" if a%2==0 else "Odd")
# print(check(5))


# #8.write function to find largest of 2 numbers 
# def largest (numbers):
#     return max(numbers)


# #9.write function to the area of the rectangle 
# def area(length,width):
#     return(length*width)
# print(area(10,2))


# #10.write function to calculate factorial of number 
# # def fact (n):
# #     reuslt = 1
# #      return "factorial"       


# print(               )

# #----------------------------------------------------------------------------------------------------
# # Local And Global Variables 

# counter = 0
# def number (*num):
#     global counter
#     for i in num:
#         if i%2==0:
#             counter = counter+1
#     print(counter)  

# number(1,2,3,4,5,6,7,8,9,10,11,12)
      

    
# sum = 0
# def number (*num):
#     global sum
#     for i in num:
#         sum = sum+i
#     print(sum)  

# number(1,2,3,4,5,6,7,8,9,10,11,12)


# even_sum = 0
# odd_sum = 0
# def number (*num):
#     global even_sum
#     global odd_sum
#     for i in num:
#         if i % 2== 0:
#             even_sum =even_sum+i
#         else:
#             odd_sum=odd_sum+i
#     print(even_sum)
#     print(odd_sum)

# number(1,2,3,4,5,6,7,8,9,10,11,12)


# print("Vovels and Cons")

# vowels = 0
# consonants = 0 
# def word (string):
#     global vowels
#     global consonants
#     for i in string:
#         if i in " a e i o u ":
#             vowels +=1
#         else:
#             consonants+=1
#     print(vowels)
#     print(consonants)

# word("suraj")



#-----------------------------------------------------------------------------------------------------------
#1. create a function to print "welcome python"
def welcome ():
    return("Welcome Python")
print(welcome())


#2.create a function to print your name 
def name (enter_your_name):
     print(enter_your_name)
name("Ninad")

#3.create a function to display sum of two numbers 
def sum (a,b):
    return(a+b)
print(sum(10,20))


#4.create a function that accepts one number and prints it.
def number (num):
    print(num)
number(55)


#5. Create a function that accept two numbers and print their sum 
def addition(a,b):
    return(a+b)
print(addition(55,5))


#6.create a function that accepts two numbers and prints their multiplication 
def mul (a,b):
    return(a*b)
print(mul(5,5))


#7.create a function that returns square of number 
def sqr(a):
    return(a**2)
print(sqr(5))

#8.create a function that returns cube of a number 
def cube (a):
    return(a**3)
print(cube(3))


#9.Create a function that returns sum of three numbers 
def sum (a,b,c):
    return(a+b+c)
print(sum(10,5,5))


#10.Create a function to check whether the number is even or odd
def check (a):
    return("even" if (a%2==0)else "odd")
print(check(5))
print(check(10))


#11.create a function to check whether the function is positive,negative or zero
def check(a):
    if a>0:
        return("Positive")
    elif a==0:
        return("Zero")
    else:
        return("negative")
print(check(0))
print(check(1))
print(check(-2))


#12.create a function to find greater number between two numbers 
def greater (a,b):
    if a>b:
        print(a, "is greater")
    else:
        print(b, "is greater")
greater(10,20)
greater(55,5)


#13.create a functionto chech whether the person id=s eligible to vote 
def eligible (age,country):
    if age >= 18:
        if country=="india":
            print("Person is eligible to vote")
        else:
            print("not a citizen of india")
    else:
        print("under age")
eligible(25,"india")
eligible(17,"india")


#14.create function to print numbers from one to ten
def numbers(*num):
    for i in num:
        print(i)
numbers(1,2,3,4,5,6,7,8,9,10)


#15.create a function to print multiplication table of given number 
def table (a):
    for i in range(1,11):
        table1=a*i
        print(table1)
table(5)


#16.create a function to find sum of number from 1 to n

def sum (a):
    ref=0
    for i in range(1,a+1):
        ref=ref+i
    print(ref)
sum(5)
sum(100)



#17.create a function that accepts the name with default value "Student"
def greet(name="Student"):
    print("Hello",name)
greet()
greet("Ninad")


#18.create a function that accepts name and age using keywords and arguments 



#19.create a function that accepts a list and returns its length 






#-------- Intermediate Questions -------------------------------------------------------------------
#1. Create a function to check whether the given number is prime or not 



# #2.create a function to check given number is palindrome 
# reverse=0
# original=(a)
# def palindrome(a):
    
#     while a>0:
#         digit = a%10
#         reverse=reverse*10+digit
#         a=a//10
# if original == reverse:
#     print("Palindrome")
# else:
#     print("not palindrome")  

# palindrome(45)      





#------- Lambda Function -------------------------
#1.write lambda function that takes string and returns it in all uppercase 
upper_case = lambda x: x.upper()
print(upper_case("ninad"))

#2.create a lambda function that takes number and returns "even" if it is divisible by 2 or odd
number = lambda x: "even" if x %2==0 else "odd"
print(number(44))

#3.write lambda function that takes two arguments price and tax with default value 
# of 0.05 and return total price after tax
total = lambda price,tax=0.05:price*tax+price
print(total(100,))

#4.use max 
words = [("")]


#--------------------------------------------------------------------------------------------------------
#---------  HIGHER ORDER FUNCTIONS -------------------------------

def square(func,a):
    return func(a)

def sqr (x):
    return(x**2)

print(square(sqr,5))



#higher order function using lambda function
numbers = [1,2,3,4,5]
square = list(map(lambda x:x**2,numbers))
print(square)


#----------------------------------------------------------------------------------------------------
#Recursive function 

def sum (n):
    if n ==0:
        return 0
    return n + sum(n-1)

print(sum(10))

#print even numbers from 1 to n 
def even (n,current=2):
    if current>n:
        return
    print(current)
    even(n,current+2)

even(10)


def odd (n,current=1):
    if current>n:
        return
    print(current)
    odd(n,current+2)

odd(20)



#count sum of number from 1 to n 
def sum (n)