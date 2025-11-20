from operator import index
from xml.dom.minidom import ProcessingInstruction

import numpy as np
import pandas as pd

data={
    'name':['messi','ronaldo','neymar','suarez','bale','benzema'],
    'age':[80,25,45,81,30,56],
    'dep':['it','hr','it','it','hr','hr'],
    "salary":[100,200,300,400,500,600]
}
df=pd.DataFrame(data)

df1=df[(df['age']>=80) & (df['dep']=='it')]
df2=df1.sort_values(by='age',ascending=False)
print(df2)


# loc iloc
print("loc iloc")

data={
    'name':['messi','neymar','ronaldo','suarez','bale','benzema'],
    'age':[20,22,23,24,25,26]
}
df=pd.DataFrame(data,index=['a','b','c','d','e','f'])
print(df.loc['a'])
print(df.loc[['a','b']])
print(df.iloc[0])
print(df.iloc[0:3])


# astype
print("as type")

data={
    'name':['shaheer','messi','ronaldo'],
    'age':[20,38,40]
}
df=pd.DataFrame(data)
print(df['age'].astype(float))


# merge
print("merge")

data={
    'name':['messi','ronaldo','neymar'],
    'num':[1,2,3]
}
df=pd.DataFrame(data)
data={
    'name':['bale','benzema','suarez'],
    'num':[2,3,4]
}
df1=pd.DataFrame(data)
merge=pd.merge(df,df1, on='num')
print(merge)


# concat
print("concat")

data={
    'name':['messi','neymar','suarez'],
    'age':[38,34,39]
}
df=pd.DataFrame(data)
data={
    'name':['ronaldo','bale','benzema'],
    'age':[40,41,42]
}
df1=pd.DataFrame(data)
concat=pd.concat([df,df1])                  # axis=1 on col wise
print(concat)


# sort\
print("sort")

data={
    'name':['shaheer','messi','ramos','fida'],
    'age':[20,38,39,55]
}
df=pd.DataFrame(data)
print(df['age'].sort_values(ascending=False))                   # true or ascending order


# groupby
print("groupby")

data={
    'dep':['it','hr','data','it','hr','data'],
    'mark':[100,200,150,110,100,500]
}
df=pd.DataFrame(data)
print(df.groupby('dep')['mark'].sum())
print(df.groupby('dep')['mark'].mean())
print(df.groupby('dep')['mark'].median())
print(df.groupby('dep')['mark'].describe())
print(df.groupby('dep')['mark'].std())


# rename
print("rename")

data={
    'name':['messi','ronaldo','neymar'],
    'age':[20,30,40]
}
df=pd.DataFrame(data)
df.columns=['full name','years old']
print(df)

print("replace")
data={
    'name':['messi','neymar','ronaldo'],
    'age':[38,40,34]
}
df=pd.DataFrame(data)


# set index and reset
print("set index")
data={
    'name':['messi','ronaldo','neymar'],
    'age':[38,40,34]
}
df=pd.DataFrame(data)

print(df.set_index('name'))

print("reset index")
print(df.reset_index())


# isnull
print("isnull")
data={
    'name':['messi',None,'ronaldo',None],
    'age':[38,40,None,32]
}
df=pd.DataFrame(data)
print(df.isnull())                              # show true or false value
print(df.isnull().sum())                        # how many values are empty


# bfill and ffill
print('bfill')

data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[20,None,30,None]
}
df=pd.DataFrame(data)
print(df.bfill())

print("ffill")
print(df.ffill())

print(df.fillna(0))


# removing the missing data dropna
print("dropna")
data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[20,None,30,None]
}
df=pd.DataFrame(data)
print(df.dropna())


# removing duplictes
print("removing duplicates")
data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[20,None,30,None]
}
df=pd.DataFrame(data)
print(df.fillna(0))
print(df.drop_duplicates())
print(df.duplicated())                  # check the duplicates


# rename and replace the data
print('rename the data')
data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[20,None,30,None]
}
df=pd.DataFrame(data)
df.rename(columns={'name':'full name','age':'years old'},inplace=True)
print(df)

print("replace data")
data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[20,None,30,None]
}
df=pd.DataFrame(data)
df.replace({'messi':'MESSI','ronaldo':'RONALDO'},inplace=True)
print(df)


# boolean indexing
print("boolean")

data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[21,23,18,17],
    'salary':[100,200,99,98]
}
df=pd.DataFrame(data)
df1=df[(df['salary']>100)&(df['age']>20)]
print(df1)


