import pandas as pd
data=pd.DataFrame({"name":["y","N","a","s","h"],
    "mark":[33,22,11,None,00],
    "id":[1,2,3,4,5],
    "salary":[3252,None,3124,2524,4245]})
df=pd.DataFrame(data)
print(df)

df_data=pd.DataFrame({"id":[1,2,3,4,5],
         "last_orders":[3,4,6,2,6]})
#vertically
#horizontally
#pc.concate(df1,df2,axis=0,ignore_)
concat=pd.concat([data,df_data],axis=1,ignore_index=True)
print("the final concat is \n\n")
print(concat)
