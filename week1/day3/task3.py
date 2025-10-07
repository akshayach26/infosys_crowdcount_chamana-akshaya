colors={"red","green","blue"}
colors.add("yellow")
print(colors) # {'red', 'yellow', 'green', 'blue'}
colors.update(["black","white"])
print(colors) # {'red', 'green', 'white', 'black', 'yellow', 'blue'}
colors.remove("red")
print(colors) # {'green', 'white', 'black', 'yellow', 'blue'}
colors.discard("pink")
print(colors) # {'green', 'white', 'black', 'yellow', 'blue'}
item=colors.pop()
print(colors) # (one item removed randomly)
colors.clear()
print(colors) # set()
