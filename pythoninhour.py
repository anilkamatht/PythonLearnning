# This is my first Python program
"""
print("I like pizza!")
print("It's really good!")

# variable = A reusable container for a value (String, integer, float, boolean)
#  The variable behaves as if it was the value that it contains

full_name = "Bro Code"
age = 25
gpa = 3.2
is_student = False

print(f"Hello {full_name}")

print(f"You are {age} years old")
print(f"Your gpa is {gpa}")
print(f"Are you a student?:{is_student}")

if is_student:
    print("You are a student")
else:
    print("You are NOT a student")

# arithmetic = + addition
#              - subtraction
#              * multiplication
#              / division
#              // integer division (returns an integer)
#              % remainder

#friends = 10

#remaining_friends = friends % 3

# friends = friends + 3
# friends +=9
# print(friends)
#friends = friends - 2
#friends -=1
#friends = friends * 3
#friends *=9
#friends /=  3
#friends //=  3
#print(remaining_friends)

# Typecasting = the process of converting a variable from one data type to another
 #                str(), int(), float(), bool()

name ="Bro code"
age = 25
gpa = 3.2
is_student = True

gpa = int(gpa)

print(gpa)

age = float(age)

print(age)

age = str(age)

print(age)

name = bool(name)
print(name)



print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))


name = input ("Enter your name: ")
age = int(input("Enter your age: "))

age += 1
print(name)
print(type(name))
print(type(age))
print(f"Hello {name}!")
print(f"you are {age} years old!")



# if statements = execute some code only if a condition is True
#                 they allow for basic decision-making
#                  (if, elif, else)

age = int(input("Enter your age: "))
has_ticket = True
price = 10.00

if age>=65:
    print("You are a senior citizen")
    print(f"The ticket price for a senior is ${price * 0.75}")
#elif age >= 18:
   # print("You are an adult")
elif age < 0:
    print("You haven't been born yet")
    print(f"The ticket price for an adult is ${price}")
#elif age == 0:
   # print("You were just born")
else:
    print("You are a child")
    print(f"The ticket price for a child is ${price * 0.5}")


if has_ticket:
    print("You may enter, you have a ticket")
else:
        print("You need to buy a ticket")



# logical operators = evaluate multiple conditions (or, and, not)
#                    or = at least one condition must be true
#                    and = both condition must be true
#                    not =inverts the condition (not False, not True)

temp = 20
# is_raining = True
is_sunny = False

#if temp > 35 or temp < 0 or is_raining:
   #  print("The outdoor event is cancelled")
#else:
   # print("The outdoor event is still scheduled")

if temp >= 28 and is_sunny:
    print("It is HOT outside")
    print("It is Sunny")
elif temp <= 0 and is_sunny:
    print("It is COLD outside")
    print("It is Sunny")
elif temp < 28 and temp > 0 and is_sunny:
    print("It is WARM outside")
    print("It is Sunny")
elif temp >= 28 and not is_sunny:
    print("It is HOT outside")
    print("It is Cloudy")
elif temp <= 0 and not is_sunny:
    print("It is COLD outside")
    print("It is Cloudy")
elif  28 > temp > 0 and not is_sunny:
    print("It is WARM outside")
    print("It is Cloudy")


# While loop = Used to repeat a block of code as long as a condition remains 'True'
# We check the condition at the end of the loop

#while 1 == 1:
   # print("I am stuck in a loop!")


name = input("Enter your name: ")

while name == "":
    name = input("Enter your name: ")

age = int(input("Enter your age: "))

while age < 0:
    print("Age can't be less than 0")
    age = int(input("Enter your age: "))

print(f"Hello {name}!")
print(f"You are {age} years old")

"""




















