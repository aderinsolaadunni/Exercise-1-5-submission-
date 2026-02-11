#Exercise 1
#Create a class called Student.
class student:
#Exercise 2
#Add an __init__ method that takes name and age.
    def __init__(self,name,age):
#Exercise 3
#Inside the __init__ method, store name and age using self.
        self.name = name
        self.age = age
#Exercise 
#Create two Student objects with different names and ages.
student1 = student('Ibukun',2)
student2 = student('Amarachi',18)
#Exercise 5
#Print the name of the first student.
print(student1.name)

#SECTION B — ATTRIBUTES
#Exercise 6
#Add an attribute called grade to the Student class.
class student:
     # OR class attribute (shared by all):
    valid_grades = ('A+', 'A', 'B', 'C')
    def __init__(self,name,age, grade):
         self.name = name
         self.age = age
         self.grade = grade
#Exercise 7
#Create a student with a grade and print the grade.
student3 = student('Rebecca',12 ,'A+')
print(student3.grade)


#Exercise 8
#Change the grade of a student and print the new grade.
student3.grade ='B'
print(student3.grade)

#SECTION C — METHODS
#Exercise 9
#Add a method called introduce that prints:
#“Hello, my name is ___ and I am ___ years old.”
class student:
     # OR class attribute (shared by all):
    valid_grades = ('A+', 'A', 'B', 'C')
    def __init__(self,name,age, grade):
         self.name = name
         self.age = age
         self.grade = grade
    def introduce(self):
        print(f' Hello, my name is {self.name} and I am {self.age} years old.')
student1 = student('Ibukun',2,'C')
student2 = student('Amarachi',18,'A')
student3 = student('Rebecca',12 ,'A+')

#Exercise 10
#Call the introduce method for one student.
student1.introduce()

#Exercise 11
#Create a method called is_adult that prints "Adult" if age is 18 or above, otherwise prints "Minor".
class student:
     # OR class attribute (shared by all):
    valid_grades = ('A+', 'A', 'B', 'C')
    def __init__(self,name,age, grade):
         self.name = name
         self.age = age
         self.grade = grade
    def introduce(self):
        print(f' Hello, my name is {self.name} and I am {self.age} years old.')
    def is_adult(self):
        if self.age >= 18:
            print('Adult')
        else:
            print('Minor')
student1 = student('Ibukun',2,'C')
student2 = student('Amarachi',18,'A')
student3 = student('Rebecca',12 ,'A+')
student4 = student('patience',37,'A+')
student4.is_adult()

#SECTION D — PRACTICE WITH MULTIPLE OBJECTS
#Exercise 12
#Create three Student objects and store them in a list.
class student:
     # OR class attribute (shared by all):
    valid_grades = ('A+', 'A', 'B', 'C')
    def __init__(self, name,age, grade):
         self.name = name
         self.age = age
         self.grade = grade
    def introduce(self):
        print(f' Hello, my name is {self.name} and I am {self.age} years old.')
    def is_adult(self):
        if self.age >= 18:
            print('Adult')
        else:
            print('Minor')
students =[student('Ibukun',2,'C'),
student('Amarachi',18,'A'),
student('Rebecca',12 ,'A+'),
student('patience',37,'A+')]

#Exercise 13
#Use a loop to print the name of each student in the list.
for student_obj in students:
    print(f'Name: {student_obj.name}')
    print(f'Name: {student_obj.name}, Grade: {student_obj.grade}')

i = 0                                    # Start at position 0
while i < len (students): 
    student = students[i]                  
    print(f' {student.name}')                    # Print item AT position i
    i += 1  

#Exercise 14
#Use a loop to call the introduce method for each student.
i = 0                                    # Start at position 0
while i < len (students): 
    student = students[i]                  
    student.introduce()               # Print item AT position i
    i += 1                               # Move to next position

for student in students:
    student.introduce()

#SECTION E — APPLYING OOP
#Exercise 15
#Create a class called Car with attributes brand and speed.
class Car:
    def __init__ (self, color, brand, speed):
        self.brand = brand
        self.color = color
        self.speed = speed  
    
#Exercise 16
#Create two Car objects with different brands and speeds.
car = Car('white','Toyota',160)
car1 = Car ('Black','B.M.W',180)
#Exercise 17
#Add a method called drive that prints:
#“The car is driving at ___ km/h.”
class Car:
    def __init__ (self, color, brand, speed):
        self.color = color
        self.brand = brand
        self.speed = speed  
    def drive(self):
        print(f'The car is driving at {self.speed} km/h.')
car = Car('white','Toyota',160)
car1 = Car ('Black','B.M.W',180)  
print(car1.color)
   
#Exercise 18
#Call the drive method for each car.
car.drive()
car1.drive()

#SECTION F — BANK ACCOUNT PRACTICE
#Exercise 19
#Create a class called Bank Account.
class Bank_Account:

#Exercise 20
#Add an attribute called balance.
    def __init__(self, balance):
        self.balance = balance
#Exercise 21
#Create a method called deposit that adds money to balance.
    def deposit(self):
        print(f'Deposited 3000 dollars to {self.balance}')
#Exercise 22
#Create a method called withdraw that subtrclacts money from balance.
    def withdraw(self):
        print(f'Withdraw 2000 dollars from {self.balance}')
#Exercise 23
#Create an object and test deposit and withdraw.
savings = Bank_Account(4000)
print(savings.balance)
savings.deposit()
savings.withdraw()


class Bank_Account:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount   #addition
        print(f'Deposited ${amount} - New balance: ${self.balance}')
    def withdraw(self,amount):
        self.balance -= amount 
        print(f'Withdraw ${amount} - New balance: $ {self.balance}')
savings = Bank_Account(4000)
print(savings.balance)
savings.deposit(2000)
savings.withdraw(1000)


#SECTION G — THINKING QUESTIONS
#Exercise 24
#In your own words, explain what a class is. animashaun
#
#Exercise 25  leah
#In your own words, explain what an object is.
#When you create an object of a class, self refers to that specific object.
# Allows the object to store and access methods and its own data (attributes)
# Example
# Self.name = name
# Stores the name in the object we are creating.
# Exercise 25
# In your own words, explain what an object is.
# An object is a specific instance of a class that holds data and can perform actions defined by the class.
 
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
 
# # creating an object
# person1 = Person("Leah", 25)
 
#Exercise 26
#What is the purpose of the __init__ method?
# When you create an object of a class, self refers to that specific object.
# Allows the object to store and access methods and its own data (attributes)
# Example
# Self.name = name
# Stores the name in the object we are creating.
#Exercise 27

#What does self represent?

#SECTION H — MINI CHALLENGE
#Exercise 28
#Add a method to Student that increases age by 1.
class student:
     # OR class attribute (shared by all):
    valid_grades = ('A+', 'A', 'B', 'C')

    def __init__(self, name,age, grade):
         self.name = name
         self.age = age
         self.grade = grade

    def introduce(self):
        print(f' Hello, my name is {self.name} and I am {self.age} years old.')

    def is_adult(self):
        if self.age >= 18:
            print('Adult')
        else:
            print('Minor')

    def age_increase(self):
        self.age += 1 
        print(f' {self.name} new age is {self.age} years old')

students =[student('Ibukun',2,'C'),
student('Amarachi',18,'A'),
student('Rebecca',12 ,'A+'),
student('patience',37,'A+')]

students[0].age_increase()

for student in students:
    student.age_increase()  # Calls method on EACH object!

#Exercise 29
#Add a method to Car that increases speed.class Car:
class Car:
    def __init__ (self, color, brand, speed):
        self.color = color
        self.brand = brand
        self.speed = speed  

    def drive(self):
        print(f'The car is driving at {self.speed} km/h.')

    def speed_increase(self):
        self.speed += 20
        print(f'{self.brand} new speed is {self.speed}')

car = Car('white','Toyota',160)
car1 = Car ('Black','B.M.W',180)  
car.speed_increase()
car1.speed_increase()
   

#Exercise 30
#Create your own class (any idea) with:
#• At least 2 attributes
#• At least 1 methodcl
class Bag:
    def __init__(self,brand,color,price):
        self.brand = brand
        self.color = color
        self.price = price
    def size(self):
        print(f' {self.brand} size is large')

Bag1 = Bag('gucci','brown', '$1000')
Bag2 = Bag('Birkin','Black','$5000')

Bag1.size() # printing method
print(Bag1.color)   #attribute
