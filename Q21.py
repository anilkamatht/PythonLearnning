# if = Do some code only IF some condition is True
#  Else do something else


age = int(input("Enter your age: "))

if age >= 100:
    print("You are too old to sign up")
elif age >= 18:
    print("you are now signed up!")
elif age < 0:
    print("You haven't been born yet!")
elif age >= 100:
    print("You are too old to sign up")
else:
    print("you must be 18+ to sign up")


response = input("Would you like food? (Y/N): ")

if response == "Y":
    print("Have some food!")
else:
    print("No food for you!")


name = input("Enter your name: ")

if name == "":
    print("You did not type in your name!")
else:
    print(f"Hello {name}")


for_sale = False

if for_sale:
     print("This item is for sale")
else:
    print("This item is not for sale")

online = False

if online:
    print("the user is online")
else:
    print("the user is offline")



