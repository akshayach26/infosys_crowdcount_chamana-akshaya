x=int(input())
y=int(input())
o=C(x,y)
print(o.add())
print(o.sub())
print(o.mul())
print(o.div())
# Multiple
class A: 
    def f(self): 
        return "A"
class B: 
    def f(self): 
        return "B"
class C(A,B): 
    pass
print(C().f())

# Multilevel
class A: 
    def f(self): 
        return "A"
class B(A): 
    pass
class C(B): 
    pass
print(C().f())

# Hierarchical
class A: 
    def f(self): 
        return "A"
class B(A): 
    pass
class C(A): 
    pass
print(B().f(),C().f())

# Hybrid
class A: 
    def f(self): 
        return "A"
class B(A): 
    pass
class C(A): 
    pass
class D(B,C): 
    pass
print(D().f())