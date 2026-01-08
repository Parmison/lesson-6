import pandas as pd

DF = pd.read_csv("/Users/parmisazizi/Downloads/Coding Documents/Data sience/__pycache__/titanic.csv")

print(DF.head())
print(DF.shape)
print(DF.info())

#creating a new column in the dataframe

DF["TAS"] = DF["Fare"]*3
print(DF.head())

#renaming the columns

column_rename = DF.rename(columns = {"Pclass":"passenger class","Sibsp":"Siblings"})
print(column_rename.info())

#performing mathematical opperations on multiple columns

print(DF["Age"].mean())
print(DF[["Age","Fare"]].mean())
print(DF.agg({"Age":["min","max","median"],"Fare":["min","max","median"]}))