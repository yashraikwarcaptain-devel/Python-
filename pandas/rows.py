#head() & tail()
#head(n)->show top rows 
#tail(n)->last rows will show on there 
import pandas as pd
df=pd.read_excel("workbook.xlsx")
print("display the first rows")
print(df.head(5))
print("display the last rows")
print(df.tail(5))