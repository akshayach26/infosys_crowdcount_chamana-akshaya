a=8
b=2
op=input("Enter operator (+,-,*,/,%,//,**): ")
match op:
    case "+":
        print(a+b) # 10
    case "-":
        print(a-b) # 6
    case "*":
        print(a*b) # 16
    case "/":
        print(a/b) # 4.0
    case "%":
        print(a%b) # 0
    case "//":
        print(a//b) # 4
    case "**":
        print(a**b) # 64
    case _:
        print("Invalid operator")
