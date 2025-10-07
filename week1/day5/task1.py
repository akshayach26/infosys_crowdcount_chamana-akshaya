def fib(n):
    if n<=1:
        return n
    else:
        return fib(n-1)+fib(n-2)
n=6
for i in range(n):
    print(fib(i),end=" ") # 0 1 1 2 3 5

def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
print("\n",fact(5)) # 120
