#NAN()
#none(for object data type)
#isnull()
#true-non is missing 
#false-value present
import pandas as pd
data={"name":["y",None,"a","s","h"],
    "mark":[33,22,11,None,00],
    "city":["ind","ujn","ujn","mumb",None],
    "salary":[3252,None,3124,2524,4245]}
df=pd.DataFrame(data)
print(df)
#for find missing ->isnull() and .sum() for see how much or where is the missing values 
print(df.isnull().sum())

#dropna()
#axis=0 is cutting rows 
#axis =1 is cutting column 

# df.dropna(axis=0,inplace=True)
# print(df)


#fillna()
print("\nMissing values:")
print(df.isnull().sum())

df['name'].fillna("Unknown", inplace=True)
df['mark'].fillna(df['mark'].mean(), inplace=True)
df['city'].fillna(df['city'].mode()[0], inplace=True)
df['salary'].fillna(df['salary'].mean(), inplace=True)
print(df)