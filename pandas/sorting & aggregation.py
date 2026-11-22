#sorting data
import pandas as pd
data={"name":["y",None,"a","s","h"],
    "mark":[33,22,11,None,00],
    "city":["ind","ujn","ujn","mumb",None],
    "salary":[3252,None,3124,2524,4245]}
df=pd.DataFrame(data)
print(df)
#sorting data in a colum -> sort_values(by->column name,true/ascending descending )
df.sort_values(by="name",ascending=True,inplace=True)
print(df)

#sorting_value(by=[name,name],ascending=true/false,inplace=true)
df.sort_values(by=["name","salary"],ascending=False,inplace=True)
print(df)