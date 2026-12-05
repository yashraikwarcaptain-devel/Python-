from sklearn.tree import DecisionTreeClassifier
x=[[230,1500,23.42],
   [534,0,125.34],
   [5342,123,53.3],
   [1310,123,00.7],
   [1000,40,230.2],
   [234,0,25.3]]
y=[1,0,1,1,1,0]
model=DecisionTreeClassifier(random_state=42)
model.fit(x,y)
Y=[[3000,420,249]]
R=[[1000,0,20]]
print("Y loan is : ","approved" if model.predict(Y)[0]==1 else "rejected")
print("R loan is : ","approved" if model.predict(R)[0]==1 else "rejected")
