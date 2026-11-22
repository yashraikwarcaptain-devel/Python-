import pandas as pd
data={"name":["y","a","s","h"],
    "mark":[33,22,11,00],
    "city":["ind","ujn","ujn","mumb"],
    "salary":[3252,3124,2524,4245]}
df=pd.DataFrame(data)
print(df)

#  .loc[]
#df.loc[row_index,"column name"]=new value
df.loc[0,"salary"]=5000
print(df)

#for updating multiple values 
df["salary"]=df["salary"]*1.50
print(df)