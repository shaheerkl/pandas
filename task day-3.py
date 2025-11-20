import numpy as np
import pandas as pd

# DAY FOUR TASKS

# 1- chek for null values in a DataFrame.
data = {
    'name':['messi',None,'ronaldo',None,'neymar',None],
     'age':[22,23,None,None,34,None]
}
df = pd.DataFrame(data)
print(df.isnull())


# 2-Fill missing values with 0.
data={
    'name':['messi',None,'ronaldo',None,'neymar',None],
    'age':[22,23,None,None,34,None]
}
DF=pd.DataFrame(data)
print(df.fillna(0))





# 3- Fill missing values in the Salary column with the mean
data={
    "name":['messi','neymar','ronaldo','suarez','bale'],
    'salary':[100,200,None,300,None]
}
df = pd.DataFrame(data)
df.fillna(df['salary'].mean(),inplace=True)
print("df after replacing with mean:")
print(df)


# 4-Drop all rows where more than 1 column has missing values.
data={
    'name':['messi',None,'ronaldo',None,'neymar',None],
    'age':[22,None,24,None,26,None]
}
df=pd.DataFrame(data)
print("removing the rows: \n",df.dropna())


# 5-replace missing values in a column with the previous row’s value (ffill).
data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[22,None,24,None]
}
df=pd.DataFrame(data)
print(df.ffill())


