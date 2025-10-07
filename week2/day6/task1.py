class C:
    def __init__(s,a,b):
        s.a=a
        s.b=b
    def add(s):
        return s.a+s.b
    def sub(s):
        return s.a-s.b
    def mul(s):
        return s.a*s.b
    def div(s):
        return s.a/s.b

x=int(input())
y=int(input())
o=C(x,y)
print(o.add())
print(o.sub())
print(o.mul())
print(o.div())
