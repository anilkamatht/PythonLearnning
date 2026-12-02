def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last


full_name1 = create_name("bro", "code")
full_name2 = create_name("spongebob", "squarepants")


print(full_name1)
print(full_name2)


