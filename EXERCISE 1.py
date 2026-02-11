#SECTION A — BASICS & VARIABLES (1–5) 
#1. Create a variable called age and store your age. Print it. 
Age = 20
print(Age)

#2. Create two variables a and b with values 10 and 5. Print their sum.
a = 10
b = 5
print(a+b)

#3. Multiply two numbers and print the result. 
x = 20
y = 5
print(x*y)
print(20*5)

#4. Divide 20 by 4 and print the result. 
print(20/4)
print(20//4)

#5. Write a program that prints “Python is fun”. 
print('Python is fun')


#SECTION B — USER INPUT (6–8) 
#6. Ask the user for their name and print “Hello” followed by their name. 
name = input('what is your name:')
print('Hello' + ' ' + name)
print('Hello', name)

#7. Ask the user for two numbers and print their sum. 
num1 = float(input('enter a number:'))
num2 = float(input('enter a Second number:'))
print(num1 + num2)

#8. Ask the user for their age and print how old they will be next year. 
age = int(input('Enter your age:'))
next_age = age + 1
print('Next year you will be', age + 1)
print(f'your next age is {next_age}')

#SECTION C — OPERATORS & LOGIC (9–12) 
#9. Write a program that checks if a nuber is greater than 10. 
num = int(input('enter a number:'))
print(num > 10)

num = int(input('enter a number:'))
if num > 10:
    print('your number is greater than 10')
else:
    print('your number is less than 10')

num = int(input('enter a number:'))
if num >10:
    print('your number is greater than 10')
elif num == 10:
   print('your number is exactly 10')
else:
    print('your number is less than 10')
            


#10. Write a program that checks if a number is even or odd. 
number = int(input('enter a number:'))
if number % 2 == 0:
    print('your number is an even number')
else:
    print('your number is an odd number')

#11. Compare two numbers and print True if they are equal.
num1 = int(input('enter a number:'))
num2 = int(input('enter a Second number:'))
print(num1 == num2) 
print('True' if num1 == num2
      else 'False')

num1 = int(input('enter a number:'))
num2 = int(input('enter a Second number:'))
if num1 == num2:
    print('True')
else:
    print('False')



#12. Write a program that checks if a number is between 1 and 100.
numbers = int(input('enter a number:'))
print(1<=numbers<=100)

numbers = int(input('enter a number:'))
if 1<=numbers<=100:
    print('Number is ok')
else:
    print('number is not ok')



#SECTION D — IF / ELSE (13–16) 
#13. Write a program that prints “Pass” if a score is 50 or above, otherwise print “Fail”. 
score = int(input('enter a score:'))
if score >=50:
    print('Pass')
else:
    print('fail')


#14. Ask the user for their age and print “Adult” or “Minor”. 
User = int(input('Enter your age:'))
if User <= 17:
    print('Minor')
else:
    print('Adult')

#15. Write a program that checks if a number is positive or negative. 
number = int(input('Enter a number:'))
if number < 0:
     print('Negative')
else:
    print('Positive')

#16. Write a program that checks if a password equals "python123". 
password = input('Enter your Password:')
if password =='python123':
    print('success')
else:
    print('Invalid')
 


#SECTION E — LOOPS (17–20) 
#17. Use a for loop to print numbers from 1 to 10. 
number = []
for number in range(1,11):
    print(number)

#18. Use a for loop to print your name 5 times. 
name = 'Rebecca'
for i in range(5):
    print(name)

name = input('what is your name:')
for i in range(5):
    print(name)


#19. Use a while loop to print numbers from 1 to 5. 
numbers = 1
while numbers  <= 5:
    print(numbers)
    numbers += 1

#20. Use a loop to print all even numbers between 1 and 20. 
i = 2
while i <= 20:
    print(i)
    i += 2

for i in range(1, 21):
    if i % 2 == 0:
        print(i)



#SECTION F — LISTS (21–24) 
#21. Create a list of 5 fruits and print the list. 
fruits = ['Apple','Mango','Orange','Grape','Guava']
print(fruits)

#22. Print the first and last item in a list. 
fruits = ['Apple','Mango','Orange','Grape','Guava']
print(fruits [0], fruits[-1])

#23. Add a new item to a list and print the updated list. 
fruits = ['Apple','Mango','Orange','Grape','Guava']
fruits.append('Carrot')
print(fruits)

#24. Use a loop to print each item in a list. 
fruits = ['Apple', 'Mango', 'Orange', 'Grape', 'Guava', 'Carrot']
for fruit in fruits:
    print(fruit)

fruits = ['Apple', 'Mango', 'Orange', 'Grape', 'Guava', 'Carrot']  # 6 items
i = 0                                    # Start at position 0
while i < len(fruits):                   # While position < 6
    print(fruits[i])                     # Print item AT position i
    i += 1                               # Move to next position

#SECTION G — TUPLES & SETS (25–26) 
#25. Create a tuple of 3 colors and print it. 
colors = ('green','Blue','Pink')
print(colors)

colors = ('green','Blue','Pink')

# Tuple → List
color_list = list(colors)
print(color_list)  # ['green', 'Blue', 'Pink']

# List → Tuple  
color_tuple = tuple(color_list)
print(color_tuple)  # ('green', 'Blue', 'Pink')

#26. Create a set with duplicate numbers and print the result. 
numbers = {1,1,1,3,4,5,6,6,6,5,7,4,4,3,3,7,7,7}
print(numbers)

# SECTION H — DICTIONARIES (27–28) 
#27. Create a dictionary with your name, age, and course. Print it. 
dictionary = {'name':'Rebecca', 'age': 20, 'course':'Data science'}
print(dictionary)

#28. Print only the name from the dictionary. 
dictionary = {'name':'Rebecca', 'age': 20, 'course':'Data science'}
print(dictionary['name'])

#SECTION I — FUNCTIONS (29–30) 
#29. Write a function that prints “Welcome to Python”. 
def Welcome():
    print('Welcome to Python')
Welcome ()

#30. Write a function that takes two numbers and returns their sum. 
def get_sum():
    a = int(input('Enter first number: '))
    b = int(input('Enter second number: '))
    print(a + b)  # Return for reuse
get_sum()






