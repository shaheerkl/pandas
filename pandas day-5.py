from itertools import groupby

import pandas as pd
import numpy as np

# COMBINING AND ADVANCED FILTERING IN PANDAS

# in data analysis we often need to combine multiple data sets or perform group-based
# operations to summarize data. pandas provide merge concat and groupby tools for this


# 1- merging data frame :- merge()
# The merge() function is used to combine two DataFrames based on common columns or indexes

# example
df1= pd.DataFrame({
    "number":[1,2,3],
    "name":['messi','suarez','neymar']
})
df2=pd.DataFrame({
    "number":[2,3,4],
    'salary':[100,200,300]
})
merge=pd.merge(df1,df2, on='number', how='inner')               # works only in matching rows
merge1=pd.merge(df1,df2, on='number', how='left')               # works all rows from left dataframe    (work in 1st one)
merge2=pd.merge(df1,df2, on='number', how='right')              # works all rows from right dataframe   (works in 2nd one)
merge3=pd.merge(df1,df2, on='number', how='outer')              # works on all rows from both data frame (works in both )
print(merge)
print(merge1)
print(merge2)
print(merge3)


# 2- concatenation :- concat()
# The concat() function is used to combine multiple DataFrames either vertically (rows) or horizontally (columns).

# example
df1=pd.DataFrame({
    'name':['messi','suarez','neymar'],
    'goal':[100,90,80]
})
df2=pd.DataFrame({
    'name':['ronaldo','bale','benzema'],
    'goal':[80,70,60]
})

concat=pd.concat([df1,df2])
print(concat)

concat1=pd.concat([df1,df2], axis=0)
print(concat1)                                 # combine along rows :- for 012 012

# objs means combine these 2 dataframe

concat2=pd.concat([df1,df2], axis=1)
print(concat2)                                  # combine along columns:- for 0=messi and ronaldo like that


# 3- group operations :- groupby()
# the group operation is used to data into group based on some criteria, also known as split-apply-combine approach
# we use common aggregation like sum mean count min max agg

# example
data = {
    'trio':['msn','bbc','msn','bbc','msn','bbc'],
    'goals':[100,90,80,70,60,50]
}
df=pd.DataFrame(data)
print("mean: ")
grp_operation=df.groupby('trio')['goals'].mean()
print(grp_operation)

print("sum: ")
grp_operation1=df.groupby('trio')['goals'].sum()
print(grp_operation1)

print("count: ")
grp_operation2=df.groupby("trio")['goals'].count()
print(grp_operation2)

print("min: ")
grp_operation3=df.groupby('trio')['goals'].min()
print(grp_operation3)

print("max: ")
grp_operation4=df.groupby('trio')['goals'].max()
print(grp_operation4)

print("agg: ")
grp_operation5=df.groupby('trio')['goals'].aggregate('mean') # this can be min max mean
print(grp_operation5)



# questions
# 1-concatenate two data frames

data={
    "name":['messi','neymar','suarez'],
    'goals':[100,90,80]
}
df=pd.DataFrame(data)
data={
    "name":['ronaldo','bale','benzema'],
    'goals':[90,80,70]
}
df1=pd.DataFrame(data)

concat=pd.concat([df,df1])
print(concat)

# merge two data frame on a common column
data={
    "number":[10,9,11],
    'trio1':['messi','suarez','neymar']
}
df=pd.DataFrame(data)
data={
    "number":[7,10,9],
    'trio2':['ronaldo','bale','benzema']
}
df1=pd.DataFrame(data)
merge=pd.merge(df,df1, on='number', how='inner')
print(merge)


# group by department and calculate avg salary
data={
    'name':['messi','ronaldo','neymar','bale','suarez','benzema'],
    "trio":['msn','bbc','msn','bbc','msn','bbc'],
    'salary':[500,450,400,350,300,250]
}
df=pd.DataFrame(data)
df1=df.groupby('trio')['salary'].mean()
print(df1)


