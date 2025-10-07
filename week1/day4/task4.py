f=open("demo.txt","w")
f.write("Hello World")
f.close()
f=open("demo.txt","a")
f.write("\nWelcome to Python")
f.close()
f=open("demo.txt","r")
data=f.read()
print(data) # Hello World\nWelcome to Python
f.seek(0)
line=f.readline()
print(line) # Hello World
f.seek(0)
lines=f.readlines()
print(lines) # ['Hello World\n', 'Welcome to Python']
f.close()
import os
os.rename("demo.txt","new_demo.txt")
os.remove("new_demo.txt")
