#print 1 to 10 using while loop
i = 1
while i <=10:
    print(i)
    i = i +1
print()



#2.print numbers from 10 to 1 using while loop  
i = 10
while i >= 1:
    print(i)
    i = i-1
print()    



#3.print even numbers from 1 to 50 using while loop

i = 2
while i <=50:
    print(i)
    i = i+2
print()



#4.calculate factorial of given number using while
n = int(input("enter number: "))
fact= 1
while n >0:
    fact = fact*n
    n = n-1
print("Factorial: ",fact)
print()




#5.calculate sum of numbers from 1 - 10 
i = 1
sum=0
while i <= 10:
    sum = sum+i
    i = i+1
print(sum)
print()




#6.multiplication table of 5 using while loop
i =5 
while i <= 50:
    print(i)
    i = i+5
print()




#7.print each caharacter of string "PYTHON" using while loop
a = "PYTHON"
i = 0
while i <(len(a)):
    print(a[i],end=" ")
    i = i+1
print()



#8.calculate square of numbers from 1to 10 using while
i = 1
square = 1
while i <= 10:
    print(i,end=" ")
    square = i*i
    i = i+1
    print("Square: ",square)
print()



#.9 count total num of digit in given number using while 
#11. Add digit in given num  

# num=int(input("enter number: "))
# sum = 0
# while num > 0:
#     digit= num%10
#     sum=sum+digit
#     num//=10
# print("Sum of digits: ",sum)


num=int(input("enter number: "))
product = 1
while num > 0:
    digit= num%10
    product=product*digit
    num//=10
print("product of digits: ",product)