import numpy as np
import pandas as pd


# SELECTION IN PANDAS

# selection means choosing specific rows or columns from a dataframe or series to modify the data

# SELECTING COLUMNS
# we can select one or more columns using by its names
# examples

data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data)
print(df)
# selecting a single column
print("selecting single column")

print(df['name'])
df1=df['name']                              # use only 1[] brackets
print(df1)

# selection on a multiple columns
print("selecting multiple columns")

print(df[['name','team']])
df2=df[['name','age']]                      # use 2 [] brackets for multiple selection
print(df2)


# SELECTING ROWS
# there is mainly used loc[] and iloc[] methods
# loc and iloc is used to access the data in a series or dataframe

# loc[]
# it's used by label based(label name based)
data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
print("selecting single row")
df = pd.DataFrame(data, index=('A','B','C'))
print(df)
print(df.loc['A'])
d1=df.loc['A']                               # selecting single row
print(d1)


data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data,index=('A','B','C'))
print(df)
print("loc array : ")
print(df.loc[['A','B']])                       # select multiple rows use [[]] rows
d2=df.loc[['A','B']]
print(d2)


# using iloc[]
# used by position based(normal index position based)
print('iloc()')
data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data)
print(df)
print("iloc : ")
print(df.iloc[0])                       # selecting single row
d1=df.iloc[0]
print(d1)


data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data)
print(df)
print("iloc : ")
print(df.iloc[0:2])
d2=df.iloc[0:2]                             # multiple row selection
print(d2)


# BOOLEAN INDEXING IN PANDAS
# Boolean index means filtering data from  a dataframe or series based on true or false conditions.

data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data)
print(df)
# create boolean series
# example
d1=df['age']>34
print(d1)

# using boolean for selection
data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data)
print(df)
print("print only age over 34")
df1=df[df['age']>34]                # we can do other statement like this eg:-  < + -
print(df1)


# set index and reset index
#  SET INDEX
# It's a function that used to set columns as the index of a data frame

# example
print("SET INDEX")

data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data)
print(df)
df1=df.set_index('name')                    # NOW NAME IS USED AS INDEX
print(df1)


# IT'S not constant it's a temporary setting if we want to   constantly change this we use inplace true method
d2=df.set_index('name', inplace=True)
# now permanently its become index

# df2 = df.set_index(['City', 'Year'])
# print(df2)                            # used for multiple set_index

# RESET INDEX
# it's used to reset the index of a data frame
print("reset index")

data = {'Name': ['Asha', 'Ravi', 'Meena', 'John'],
        'Age': [21, 25, 23, 22],
        'Marks': [85, 90, 88, 79]}

df = pd.DataFrame(data)
df = df.set_index('Name')   # Set Name as index
print(df)
df_reset = df.reset_index()
print(df_reset)             # reset the default index

# if we want to remove an index use drop parameter


data = {'Name': ['Asha', 'Ravi', 'Meena', 'John'],
        'Age': [21, 25, 23, 22],
        'Marks': [85, 90, 88, 79]}

df = pd.DataFrame(data)
df = df.set_index('Name')   # Set Name as index
print(df)
df_reset= df.reset_index(drop=True)
print(df_reset)                         # the name index and values will remove


# codes:
# select a single column from a data frame

data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data)
print(df)
print("single column selection: ")
df1=df['name']
print(df1)


# Select specific rows using iloc[].
print("Select specific rows using iloc[].")
data = {
    'name':['messi','ronaldo','neymar'],
    'age': [38,40,34],
    'team':['miami','al-nassr','santos']
}
df = pd.DataFrame(data)
print(df)
print("iloc row: ")
df1=df.iloc[0]
print(df1)


# apply conditional filtering age>30
print("apply conditional filtering age over 30")

data = {
        "name": ['messi','ronaldo','neymar', 'suarez','bale','benzema'],
        "age": [38,40,28,20,45,21]
}
df =pd.DataFrame(data)
df1=df[df['age']>30]
print(df1)


# boolean indexing
# we can combine condition using :
#                         and %
#                         or
#                         not ~

# example

data = {'Name': ['Asha', 'Ravi', 'Meena', 'John'],
        'Age': [21, 25, 23, 22],
        'Marks': [85, 90, 88, 79]}

df = pd.DataFrame(data)
print(df)
print("and condition")
# and condition
# Age > 22 AND Marks > 85
df1=df[(df['Age'] > 22) & (df['Marks'] > 85)]
print(df1)

print("or condition")
# or condition
df2=df[(df['Age'] > 22) | (df['Marks'] > 85)]
print(df2)

print("not condition")
# not condition~
df3=df[~(df['Marks'] > 85)]
print(df3)
