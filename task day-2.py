import numpy as np
import pandas as pd

# select first 3 rows of a dataframe
print("select first 3 rows of a dataframe")

data = {
        "name": ['messi','ronaldo','neymar', 'suarez','bale','benzema'],
        "age": [38,40,28,20,45,21]
}
df =pd.DataFrame(data, index=['a','b','c','d','e','f'])
print("position based:  ")
df1=df.iloc[0:3]
print(df1)
print("label based: ")
df2=df.loc[['a','b','c']]
print(df2)


# select only the name column
print("select only the name column")
data = {
        "name": ['messi','ronaldo','neymar', 'suarez','bale','benzema'],
        "age": [38,40,28,20,45,21]
}
df =pd.DataFrame(data)
df1=df['name']
print(df1)


# filter rows where age >25
print("filter rows over age >25")
data = {
        "name": ['messi','ronaldo','neymar', 'suarez','bale','benzema'],
        "age": [38,40,28,20,45,21]
}
df =pd.DataFrame(data)
df1=df[df['age']>25]
print(df1)


# select rows 2-4 and columns name and age using i loc[]
print("select rows 2-4 and columns name and age using iloc[]")

data = {
        "name": ['messi','ronaldo','neymar', 'suarez','bale','benzema'],
        "age": [38,40,28,20,45,21],
        "team": ['miami','al-nassr','santos','miami','totenham','ittihad']
}
df =pd.DataFrame(data)
df1=df.iloc[2:5, 0:2]                   # 2:5= rows 2,3,4 and 0:2= col 0&1 means name age
print(df1)


# Filter rows where Salary is between 50,000 and 80,000.
print("Filter rows where Salary is between 50,000 and 80,000.")
data = {
    "name":['messi','ronaldo','neymar','suarez','bale', 'benzema'],
    "salary":[100000,90000,80000,70000,60000,50000]
}
df = pd.DataFrame(data)
df2=df[(df['salary']>=50000)&(df['salary']<=80000)]
print(df2)