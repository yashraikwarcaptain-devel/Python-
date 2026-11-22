import pandas as pd
data={"name":["y","a","s","h"],
    "mark":[33,22,11,00],
    "city":["ind","ujn","ujn","mumb"],
    "salary":[3252,3124,2524,4245]}
df=pd.DataFrame(data)
print(df)

#df.drop(column=["columnname"],inplace=true)
df.drop(columns=["mark",'salary'],inplace=True)
print(df)