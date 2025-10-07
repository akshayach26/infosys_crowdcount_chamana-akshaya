l=[x*x for x in range(5)]
print(l) # [0, 1, 4, 9, 16]
t=(x for x in range(3))
print(tuple(t)) # (0, 1, 2)
d={x:x**2 for x in range(4)}
print(d) # {0: 0, 1: 1, 2: 4, 3: 9}

def sample(*args,**kwargs):
    print(args) # (10, 20, 30)
    print(kwargs) # {'name': 'Akshaya', 'age': 21}
sample(10,20,30,name="Akshaya",age=21)
