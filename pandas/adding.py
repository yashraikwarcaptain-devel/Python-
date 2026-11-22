import pandas as pd
data={"name":["y","a","s","h"],
    "mark":[33,22,11,00],
    "city":["ind","ujn","ujn","mumb"],
    "salary":[3252,3124,2524,4245]}
df=pd.DataFrame(data)
print(df)
#adding columns
df["bonus"]=df["salary"]*.1
print(df)
#insert method by specific or any column -> df.insert(loc,"columnname,",data)
df.insert(0,"Id",[1,2,3,4])
print(df)