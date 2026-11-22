import pandas as pd
data={"name":["y","a","s","h"],
    "mark":[33,22,11,00],
    "city":["ind","ujn","ujn","mumb"],
    "salary":[3252,3124,2524,4245],
    }
df=pd.DataFrame(data)
print("sample dataframe ")
print(df)
print("name (single coulumn )" )
name=df['name']
print(name)

#for multicolumn
subsets=df[['name','city']]
print(subsets)

#high low display selection

high=df[df['mark']>15]
print(high)

#filtering 
filter=df[(df["mark"]>15) & (df["salary"]>3000)]
print(filter)

#filter by or condition 

filteror=df[(df["mark"]>15) | (df["salary"]>3000)]
print(filteror)