from heapq import merge

import numpy as np
import pandas as pd


# 1-Concatenate two DataFrames row-wise
data={
    'name':['messi','suarez','neymar'],
    'age':[20,22,24]
}
df=pd.DataFrame(data)
data={
    'name':['ronaldo','bale','benzema'],
    'age':[0,24,28]
}
df1=pd.DataFrame(data)
concat=pd.concat([df,df1], axis=0)
print(concat)


# 2-Merge employee and department DataFrames on Dept_ID.
employee={
    'emp_id':[101,102,103,104],
    'name':['messi','suarez','neymar','ronaldo'],
    'dept_id':[1,2,1,3]
}
df=pd.DataFrame(employee)
dept={
    'dept_id':[1,2,3],
    'dep_name':['miami','inter','santos']
}
df1=pd.DataFrame(dept)
merged=pd.merge(df,df1, on='dept_id')
print(merged)


# 3-Group employees by Department and find count per group.
data={
    'employees':['messi','suarez','bale','benzema','beckham','carlos'],
    'department':['ms','ms','bb','bb','bc','bc']
}
df=pd.DataFrame(data)
print(df.groupby('department').count())



# 4-Find average salary per department using groupby().
data={
    'employees':['messi','suarez','bale','benzema','beckham','carlos'],
    'department':['ms','ms','bb','bb','bc','bc'],
    'salary':[500,400,350,300,250,200]
}
df=pd.DataFrame(data)
print(df.groupby('department')['salary'].mean())



# 5-From a sales DataFrame, find the department with the highest total sales.
data={
    'employees':['messi','suarez','bale','benzema','beckham','carlos'],
    'department':['ms','ms','bb','bb','bc','bc'],
    'sales':[500,400,350,300,250,200]
}
df=pd.DataFrame(data)
total_sales=df.groupby('department')['sales'].sum()
top_dept=total_sales.idxmax()
top_sale=total_sales.max()
print(top_dept,top_sale)