class employ:
    a=1
class programer(employ):
    b=2
class manager(programer):
    c=3        
o=employ()
print(o.a)
o=programer()
print(o.a,o.b)
o=manager()
print(o.a,o.b,o.c)
    