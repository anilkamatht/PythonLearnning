# Global Variables
# Variables that are created outside of a function (as in all of the examples in the previous pages) are known as global variables.
# Global variables can be used by everyone, both inside of functions and outside.

#Create a variable outside of a function, and use it inside the function

x = "awesome"

def myfunc():
    print("Python is", x)
myfunc()

#Create a variable inside a function, with the same name as the global variable


def myfunc():
  x = "fantastic"
  print("Python is", x)
myfunc()

print("Python is " + x)

#To create a global variable inside a function, you can use the global keyword.

def myfun():
    global t
    t = "King"
myfun()

print("Python is " + t)
# To change the value of a global variable inside a function, refer to the variable by using the global keyword:
x = "time"

def myfunc():
  global x
  x = "use"

myfunc()

print("Python is " + x)









