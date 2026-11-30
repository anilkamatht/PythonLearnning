#Strings
print("Hello")
print('Hello')

print("It' alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

a = "Hello"
print(a)

#Multiline Strings
a = """ It's one of the 
      best food I have
    ever had in my lifetime."""
print(a)

#Multiline Strings
b = ''' It is one of the 
      best food I have
    ever had in my lifetime.'''
print(b)

#Stings are Arrays
a = "Hello, World!"
print(a[1])

#Looping Through a String
#Loop through the letters in the word "banana":
for x in "banana":
  print(x)

  #String Length
a = "Hello,"
print(len(a))

#Check String
txt = "The best things in life are free!"
print("free" in txt)

#Print only if "free" is present:
txt = "The best things in life are free!"
if "free" in txt:
  print("Yes, 'free' is present.")

# Check if "expensive" is NOT present in the following text:
txt = "The best things in life are free!"
print("expensive" not in txt)

#print only if "expensive" is NOT present:
txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")

# Get the characters from position 2 to position 5 (not included):
  b = "Hello, World!"
  print(b[2:4])

  #Get the characters from the start to position 5
  b = "Hello, World!"
  print(b[:5])

  #Get the characters from position 2, and all the way to the end:
  b = "Hello, World!"
  print(b[2:])

  #Use negative indexes to start the slice from the end of the string:
  b = "Hello, World!"
  print(b[-5:-2])












