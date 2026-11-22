#pd.merge(dff1,df2,on="coloumn_name,how="type of join")
import pandas as pd
data={"name":["y","N","a","s","h"],
    "mark":[33,22,11,None,00],
    "id":[1,2,3,4,5],
    "salary":[3252,None,3124,2524,4245]}
df=pd.DataFrame(data)
print(df)

df_data={"id":[1,2,3,4,5],
         "last_orders":[3,4,6,2,6]}
#order dataframe
order=pd.merge(data,df_data,on="id",how="outer")
print(order)