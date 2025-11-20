from xml.dom.minidom import ProcessingInstruction

import numpy as np
import pandas as pd

# DAY FOUR TASKS

# 1-Sort a DataFrame by Salary.
data={
    "name":['messi','ronaldo','neymar'],
    'age':[26,20,25],
    'salary':[100,90,110]
}
df=pd.DataFrame(data)
print(df.sort_values('salary', ascending=True))


# 2-get the max value of an age column
data={
    'name':['messi','ronaldo','neymar'],
    'age':[26,28,24]
}
df=pd.DataFrame(data)
print("max age: ")
print(df['age'].max())


# 3-find the average salary of employees
data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[26,28,30,34],
    'salary':[100,200,300,400]
}
df=pd.DataFrame(data)
print("avg salary: ")
print(df['salary'].median())


# 4-sort by multiple columns department and sal;ary
data={
    'name':['messi','ronaldo','neymar','suarez','bale','benzema'],
    'dep':['msn','bbc','msn','msn','bbc','bbc'],
    'salary':[500,500,300,150,300,150]
}
df=pd.DataFrame(data)
print("sort by dep")
print(df.sort_values('dep',))

print("sort by salary")
print(df.sort_values('salary',ascending=True))


# 5-Find the top three highest salary using sorting
data={
    'name':['messi','ronaldo','neymar','suarez','bale','benzema'],
    'salary':[500,400,200,300,350,250]
}
df=pd.DataFrame(data)
print(df.sort_values('salary', ascending=False).head(3))


