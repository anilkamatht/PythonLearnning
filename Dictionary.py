# dictionary = a collection of {key:value} pairs
#     ordered and changeable. No duplicates

capitals = {"USA": "Washington D.C.",
            "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}


# print(dir(capitals))
# print(help(capitals))
#print(capitals.get("Japan"))

#if capitals.get("Russia"):
  #  print("that capitals exists")
# else:
   # print("That capital doesn't exist")

#capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "Detroit"})
#capitals.pop("China")
#capitals.popitem()
# capitals.clear()
#Keys = capitals.keys()
#for key in capitals.keys():
    #print(key)

#print(Keys)

# values = capitals.values()
# for value in capitals.values():
   # print(value)
#print(values)

items = capitals.items()
print(items)
for key, value in capitals.items():
    print(f"{key}: {value}")


