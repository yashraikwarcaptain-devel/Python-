class employ:
    def __init__(self):
        print("constructor of employee")
    a=1
class programer(employ):
    def __init__(self):
        print("constructor of programmer")
    b=2
class manager(programer):
    def __init__(self):
            super().__init__()
            print("constructor of maanager")
    c=3      
o=manager()
print(o.a,o.b,o.c)
    