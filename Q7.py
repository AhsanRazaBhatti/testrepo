# Write a Python program that finds the "banana" if found, then remove it from this list:
fruits = ["banana","apple", "banana", "mango","banana"]
key="banana"
while key in fruits:
    fruits.remove(key)
print(fruits)