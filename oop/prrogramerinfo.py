class programmer:
    company ="Microsoft"
    def __init__(self,name,salary,designation):
        self.name=name
        self.salary=salary
        self.desig=designation
p=programmer("yr",200000,"hr")        
print(p.name,p.salary,p.desig,p.company)