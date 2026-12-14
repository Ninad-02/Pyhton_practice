# #age = int(input("Enter your age: "))
# #country = input("enter your country name: ")
# #state = input("enter your state: ")
# #district = input("enter your district: ")

# #if age >= 18:
#   #  if country == "India":
#         #if state == "Maharashtra":
#             ##if district == "Pune": 
#                 #print("eligible")
#             #else:
#                 #print("city is not as per rule")
#         ##else:
#             #print("state is not as per rule")
#     #else:
#        # print("country is not as per rule")
# #else:
#     #print("Age is not as per rule")                           


# #-------------- Nested if Practice Questions -------------------

# age = int(input("Enter Age: "))
# country = input("Mention Country: ")

# if age>= 18:
#     if country == "India":
#         print("Eligible to vote")
#     else:
#         print("Not citizen of India")
# else:
#     print("Underage not eligible to vote")    


# #2.

# num = int(input("enter a number: "))

# if num >= 0:
#     if num%2 == 0:
#         print("Number is Positive & Even")
#     else:
#         print("Number is Positive & Odd")  
# else:
#     print("Number is Negative")  


# #3. 
# marks = float(input("Enter marks: ")) 

# if marks >= 35:
#     print("Pass")
#     if marks > 75 :
#         print("Got Distinction")
#     else:
#         print("not eligible for distinction")
# else:
#     print("Fail")        


# #4.

# age = int(input("Enter age: "))
# learners_licence = input("Enter you have licence or not: ")

# if age >= 18 :
#     if learners_licence == "Yes":
#         print("Eligible for driving licence")
#     else:
#         print("Need learning licence")
# else:
#     print("Underage")           


# #5.

# user = input("enter user name: ")
# password = input("enter password: ")

# if user == "ninad0119":
#     if password == "0202":
#         print("user & password is valid")
#     else:
#         print("Invalid password")
# else:
#     print("Invalid Username")        


# #6.
# num = float(input("Enter number: "))

# if num > 100:
#     if num%5 ==0:
#         print("number is greater and divisible by 5")
#     else:
#         print("not divisible")
# else:
#     print("num is smaller") 


# #7.
# purchase = float(input("Enter piurchase amount: "))
# membership = input("mention membership: ")

# if purchase >= 1000:
#     if membership == "yes":
#         print("Eligible for Discount")
#     else:
#         print("not a member")
# else:
#     print("Need to purchase more")    



#8.
# a = str(input("Enter character: ")  )    

# if  a. isalpha():
#     if  a. isupper():
#         print("it is an alphabet and Upper")
#     else:
#         print("it is an alphabet and Lower")
# else:
#     print("its not an alphabet")        



#9.
# age = int(input("enter age: "))
# ticket = input("enter yes/no: ") 

# if age >=18:
#     if ticket == "yes":
#         print("Eligible to Enter")
#     else:
#         print("Need ticket")
# else:
#     print("Underage")     
# 


#10.
# attendance = float(input("enter attendance: "))
# fees = input("enter fees status: ")

# if attendance >=75:
#     if fees == "paid":
#         print("Eligible for exam")
#     else:
#         print("Fees are pending") 
# else:
#     print("Defaulter")        

#------------- 24/11/2026 ---------------------------------------------------------

# print(1,2,3,4,5,6,7,8,9,10)

# print(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20)

#1.
# n = "ninad"
# for i in n:
#     print(i)

# #2.
# numbers =[10,20,30,40]

# for i in numbers :
#     print(i) 

# #3.
# x = 10,20,15,30
# for i in x:
#     print(i)


# #4.
# for i in range(1,21,1):
#     print(i)


#---------- 24/11/2026 Practice Questions For loop ------------------------------------

# for i in range(1,11,1):
#     print(i)


# #2.
# for i in range(10,0,-1):
#     print(i)

# #3.
# for i in range(1,51,1):
#     if i%2 == 0:
#       print(i)



#4.
# for i in range(1,50,1):
#    if i%2 != 0:
#       print(i)



#5.
# a = 0
# for i in range(1,11,1):
#     a = a+i
# print('sum:',a) 

#6.

# for i in range (1,11,1):
#     print(5*i)



#7.
  




#---------- intermediate Questions -----------------------

a = 5
fact = 1
for i in range(1,a+1):
    fact = fact *i
print(fact)

#-------------------------------------------------------------------------------------------
#Nested For Loop 

# #1.
for i in range(1,4):
    for j in range(1,4):
        print("*",end=" ")
    print()


# #2. 4 x 4 number pttern 

# for i in range(1,5):
#     for j in range(1,5):
#         print(j,end=" ")
#     print()    

# #3.
# for i in range(1,4):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()

# #4.
# abc ="A","B","C"

# for i in(abc):
#     for j in range(1,4):
#         print(i,end=" ")
#     print()    


#5.

