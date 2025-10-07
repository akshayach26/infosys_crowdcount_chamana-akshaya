# Overriding
class A: 
    def f(self): 
        return "A"
class B(A): 
    def f(self): 
        return "B"
print(B().f())

# Overloading
class A: 
    def f(self,*x): 
        return sum(x)
print(A().f(1,2),A().f(1,2,3))