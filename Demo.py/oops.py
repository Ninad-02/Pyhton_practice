class car:

    def __init__(self,name,color,engine,body_type):
        self.name = name
        self.color = color
        self.engine = engine
        self.body_type = body_type

car1 = car("alto","white","petrol","hatchback")
car2 = car("i20","red","diesel","hatchback")
car3 = car("duster","black","petrol","mini_SUV")
car4 = car("xuv700","white","diesel","SUV")
car5 = car("Slavia","black","petrol","sedan")

print(car1.name,car1.color,car1.engine,car1.body_type)
print()

#---------------------------------------------------------------------------------------------------------


class circle:
    def __init__(self,radius):
        self.radius = radius

    def area (self):
        return 3.14 * self.radius**2

    def diameter(self):
        return self.radius*2

    def circumference (self):
        return 2* 3.14* self.radius


c1 = circle(5)
c2 = circle(2)
c3 = circle(3)

print(c1.area(),c1.diameter(),c1.circumference())
print()
print(c2.area(),c2.diameter(),c2.circumference())
print()
print(c3.area(),c3.diameter(),c3.circumference())
print()


#----------------------------------------------------------------------------------------------------------
#1.create a class named employees with attributes emp_id,name and salary.Create 2 objects and display details

class employees:
    def __init__(self,emp_id,name,salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

e1 = employees(101,"ram",10000)
e2 = employees(102,"seeta",12000)

print(e1.emp_id,e1.name,e1.salary)
print()
print(e2.emp_id,e2.name,e2.salary)
print()


#2. create a class named calculator with a method add() that accept 2 numbers and display their addtion 

class calculator:
    def __init__(self,num1,num2):
        self.num1= num1
        self.num2 = num2

    def add (self):
        return self.num1+ self.num2

n1 = calculator(10,5)
print(n1.add())
print()


#4.create a class named rectangle with attributes brand,model and color. Create three different objects and display

class rectangle :
    def __init__(self,length,width):
        self.length = length
        self.width = width

    def area (self):
        return self.length*self.width

r1 = rectangle(10,5)
print(r1.area())


#6.create a class named number with a method that checks whether number is even or odd 

class Number:
    def __init__(self,num):
        self.num = num

    def check (self):
        return "even" if self.num % 2 == 0 else "odd"

n1 = Number(5)
print(n1.check())
print()


#7. create a class named BankAccount with attributes account_holder and balance create method
#to deposit money and display updated balance 

class BankAccount:
    def __init__(self,account_holder,deposit,balance=10000):
        self.account_holder = account_holder
        self.balance = balance
        self.deposit = deposit 


    def updated_balance (self):
        return self.balance + self.deposit

u1 = BankAccount("ninad",5000)
print(u1.updated_balance())
print()


#8.create a class named result that accept marks for 3 subjects . Create a method to calsulate total marks 

class Result:
    def __init__(self,maths,sci,eng):
        self.maths = maths
        self.sci = sci
        self.eng = eng

    def total (self):
        return self.maths + self.sci + self.eng

s1 = Result(50,60,60)
print(s1.total())
print()


# #9.create a class named product with attribute product_name and price . create a method to calculate
# # and display price after 10% discount 

# class product:
#     def __init__(self=0.10,product_name,price):
#         self.productname = product_name
#         self.price = price

#     def discount1 (self):
#         return self.price*discount


#--------------------------------------------------------------------------------------------
#encapsulation 

class student:
    def __init__(self,student_id,name):
        self.__student_id = student_id
        self.name = name

    def get_id (self):
        return self.__student_id

s1 = student(101,"ninad")
print(s1.name,s1.get_id())

#1.create a student class with private variable __name and display using public method 
class student:
    def __init__(self,name):
         self.__name = name

    def get_name (self):
        return self.__name

s1 = student("ninad")
print(s1.get_name())


#2.create a emplpoyee class with private variable__salary. use getter and setter method to access & update 
# salary

class employee:
    def __init__(self,salary):
        self.__salary = salary

    def getter (self):
       return self.__salary

    def setter (self,salary):
        self.__salary = salary


emp1 = employee(12000)
emp1.getter()

emp1.setter(13000)

print(emp1.getter())

print()

#3. create a laptop class with public , protected and private variable and display their values using method 
class laptop:
    def __init__(self,price,model,serial_no):
        self.price = price
        self._model = model
        self.__serial_no = serial_no

    def getter (self):
        return self.__serial_no

l1 = laptop(45000,"HP-101",13365051)
print(l1._model,l1.getter(),l1.price)


#4. create a studet class with private variables __marks.Allow marks to be updated only betwn 0 and 100
class student:
    def __init__(self,marks):
        self.__marks= marks

    def setter (self,marks):
        if 0<= marks <=100:
            self.__marks = marks

        else:
            print("Invalid Marks")

    def getter(self):
        return self.__marks


s1 = student(65)
s1.setter(75)

print(s1.getter())

