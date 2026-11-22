#dataframe using dictionary
from openpyxl.workbook import Workbook
import pandas as pd
data={"name":["y","a","s","h"],
    "mark":[33,22,11,00],
    "city":["ind","ujn","ujn","mumb"]}
df=pd.DataFrame(data)
print(df)
#to made data in csv
# df.to_csv("output.csv",index=False)
#to save data in excel
# df.to_excel("output.xlsx",index=False)
#to save in jason 
df.to_json("output.json",index=False)