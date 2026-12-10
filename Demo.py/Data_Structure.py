#list Constructor

# Student = {
#     "Student_name": "ninad",
#     "student_id"  : 1234,
#     "Branch_name" : "DSDA",
#     "Branch_ID"   : 1251

# }
# b1 = list(Student.items())
# print(b1)

# b2= list(Student.values())
# print(b2)

# key_list = list(Student)
# print(key_list)


# #appending value in list 
# a1 = []
# for i in range(1,11):
#     a1.append(i)
# print(a1)

# dict = {
#     "std_name"   : "ninad",
#     "std_branch" : "DSDA",
#     "std_marks"  : 85,
#     "std_college": "ITVedant",
#     "Std_city"   : "Pune"
# }

# N= list(dict.items())
# print(N)

# N[0][1]="Parth"
# print(N)



#---7/12/2026 --- SLICING 

#1.create list of 5 numbers and print list 
# num = [2,4,6,8,10]
# print(num)

# #2.create list of 5 fruits and print first element
# fruits=["mango","banana","grapes","kiwi","orange"]
# print(fruits[0])

# #3.create list of 5 numbers and print last element 
# num = [2,4,6,8,10]
# print(num[-1])


# #4.create list and print all numbers using for loop 
# num = [2,4,6,8,10]
# for i in (num):
#     print(i)

# #5. create list of 5 numbers and find its length
# num = [2,4,6,8,10]
# length= len(num)
# print(length)


# #6. create a list of numbers and print elements using negative indexing 
# num = [2,4,6,8,10]
# print(num[ : :-1])

# #7.create list of 5 numbers and print the first 3 elements using slicing 
# num = [2,4,6,8,10]
# print(num[0:3])


# #8.create list of 5 numbers and print list in reverse order using slicing
# num = [2,4,6,8,10]
# print(num[ : :-1])


# #9.create list of 5 numbers and add element using append
# vegitable = ["tomato","potato","onion","brinjals","Spinach"]
# vegitable.append("garlic")
# print(vegitable)

#---------------------------------------------------------------------------------

#----- Strings in Data Structure  --------------------------

#1.create a string and print
a = "Python"
print(a)

#2. find length of string without using len()
a = "Python"
count = 0
for i in a:
    count = count+1
print(count)


#3.print first and last letter of string 
a = "Pyhton"
print(a[0])
print(a[5])

#4.access character using positive indexing 
a ="Python"
print(a[4])

#5. access character using negative indexing
a ="Python"
print(a[-3])


#6.print first 3 letters using slicing
a ="Python"
print(a[0:3])


#7.last 3 characters using slicing 
a ="Python"
print(a[3:])


#8. reverse the string using slicing 
a ="Python"
print(a[: : -1])


#9.Convert string into uppercase
a ="Python"
print(a.upper())


#10.convert string into lowercase
a ="Python"
print(a.lower())


#11.convert first character of string to capital 
a ="Python"
print(a.title())


#12.count how many times a perticular character appears in string 
a = "python is fun"
print(a.count('n'))

#13.replace all spaces with underscore in a string 
a = "python is fun"
b = a.replace("python","Java")
print(b)


#14.check whether given word is present in string 
a = "python is fun"
print("python" in a)

#15.remove leading and trailing spaces in string 
a = "   python is fun   "
print(a.strip())


#16.check whether the string is palindrome or not 

a = 'radar'
if a == a[: : -1]:
    print("It is palindrome")
else:
 print("none")

#17 

# a = input("enter word")
# b= 0
# if a == ['a','e','i','o','u']:
#    print
   


# #18. find count of words in string 
# a = "python is fun"
# print(len(a))



square= {x: x*x for x in range(1,11)}
print(square)


even = [x for x in range(1,11) if x%2==0]
print(even)

odd = [x for x in range(1,11) if x%2!=0]
print(odd)