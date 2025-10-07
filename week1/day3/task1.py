fruits=["apple","banana","cherry"]
fruits.append("orange")
print(fruits) # ['apple', 'banana', 'cherry', 'orange']
fruits.insert(1,"mango")
print(fruits) # ['apple', 'mango', 'banana', 'cherry', 'orange']
fruits.remove("banana")
print(fruits) # ['apple', 'mango', 'cherry', 'orange']
popped=fruits.pop()
print(fruits) # ['apple', 'mango', 'cherry']
fruits.reverse()
print(fruits) # ['cherry', 'mango', 'apple']
fruits.sort()
print(fruits) # ['apple', 'cherry', 'mango']
fruits2=["kiwi","grape"]
fruits.extend(fruits2)
print(fruits) # ['apple', 'cherry', 'mango', 'kiwi', 'grape']
