#df["column name"].mean()
#df["column name"].sum()
# df["column name"].min()
# df["column name"].max()
import pandas as pd
data={"name":["y",None,"a","s","h"],
    "mark":[33,22,11,None,00],
    "city":["ind","ujn","ujn","mumb",None],
    "salary":[3252,None,3124,2524,4245]}
df=pd.DataFrame(data)
print(df)
avg=df["salary"].mean()
print(avg)

grouped=df.groupby(["name","mark"])["salary"].sum()
print(grouped)