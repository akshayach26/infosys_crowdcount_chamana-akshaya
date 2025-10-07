a=10
b=3
op=input("Enter operator (+,-,*,/,%,//,**): ")
if op=="+":
    print(a+b) # 13
elif op=="-":
    print(a-b) # 7
elif op=="*":
    print(a*b) # 30
elif op=="/":
    print(a/b) # 3.3333333333333335
elif op=="%":
    print(a%b) # 1
elif op=="//":
    print(a//b) # 3
elif op=="**":
    print(a**b) # 1000
else:
    print("Invalid operator")
