#interpolation linear
#1-preserve data integrity
#2-smooth trends
#3 -avoid data lose
import pandas as pd
data={"name":["y","N","a","s","h"],
    "mark":[33,22,11,None,00],
    "salary":[3252,None,3124,2524,4245]}
df=pd.DataFrame(data)
print(df)
#linear,polynomial time
df['mark']=df["mark"].interpolate(method="linear")
df['salary']=df["salary"].interpolate(method="linear")

print(df)
