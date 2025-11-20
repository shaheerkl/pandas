import pandas as pd
from numpy.ma.extras import column_stack
from pandas.core.interchange.from_dataframe import primitive_column_to_ndarray

# PANDAS

# pandas is a open source python library used for working with data sets.
# it's designed for data manipulation and analysis
# founded by wes mckinney in 2008
# it's build from c language


# WHY WE USE PANDAS
# 1- To handle data easily
# 2- for data cleaning
# 3- for data analysis
# 4- fast computation
# 5- selecting and filtering data
# 6- merging and combining data sets
# 7- for data visualisation
# 8- for file handling

# PANDAS SERIES

# Pandas series like column in table
# it's a 1d array holding any data of any type

# example
a = [1,4,5]
s = pd.Series(a)
print(s)


# LABELS IN PANDAS

# labels are  the name used to identify the data
# it's used in both series and dataframe
# in pandas label is called index(position index)

# example
s = pd.Series([1,2,3],index=['a','b','c'])
print(s)


# creating series from list,array,dictionary

print("creating from list")
s = pd.Series([10,20,30])
print(s)

print("with index")
s = pd.Series([10,20,30,40], index=['a','b','c','d'])
print(s)

print("with dict")
data = {'a':10,'b':20,'c':30,'d':40}
s = pd.Series(data)
print(s)


# DATA FRAMES IN PANDAS
# data frame is multi-dimensional data sets
# it's hole table with rows and columns
# we can store diff data types like(int,float,string...)

# example
data = {
    "name": ['shaheer', 'messi', 'nasih'],
    "age": [20,38,20],
    "profession": ['developer', 'footballer', 'developer']
}
df = pd.DataFrame(data)
print(df)


# locate function
print('locate function')
# pandas use locate functions to access or modify the data in data frame or series
# it's used by loc[] function
# locate row
print("loc()")
data = {
    "name":['shaheer','messi','ronaldo'],
    "AGE": [20,38,40]
}
df = pd.DataFrame(data)
print(df.loc[0])                            # accessing the first row
print(df.loc[[0,1,]])                          # accessing 1,2 columns or multiple columns use 2[] brackets

# accessing series by locate
s =  pd.Series(['shaheer','messi','ronaldo'],index=[1,2,3])
print(s.loc[1])                            # accessing 1st value
print(s.loc[[1,2]])                         # accessing multiple values use 2 [] brackets


# named index in data frame
# we can also do index in data frame
data = {

    "name":['shaheer','messi','ronaldo'],
    "age": [20,38,40]
}
df =  pd.DataFrame(data, index=[1,2,3])
print(df)


# locate named index
# we can also access rows that used named index

data = {
    "name": ['messi','ronaldo','neymar'],
    "age": [38,40,32]
}
df = pd .DataFrame(data,index=[1,2,3])
print(df.loc[2])


# data frame using by dict
print("data frame using by dict")
data = {
    "name": ['messi', 'ronaldo',  'neymar'],
    "age": [ 38,40,32]
}
df = pd.DataFrame(data, index=[1,2,3])
print(df)

# data frame using by list
print("data frame by list")
data = [
    {"name": 'messi', 'age': 38},
    {"name": 'ronaldo', 'age': 40},
    {"name": 'neymar', 'age': 32}
]
df = pd.DataFrame(data, index=[1,2,3])
print(df)

# data frame by numpy array
print("data frame by numpy array")

import numpy as np                      # import numpy bcz we use numpy array

dat = np.array([["messi","ronaldo"],["shaheer","neymar"]])
df = pd.DataFrame(dat, index=[1,2])
print(df)


# shape index and column function in pandas
# shape function
# shape is used to get the number of rows and columns in a data frame or series

# shape-dataframe
print("shape-data frame")
data = {
    "name": ['messi', 'ronaldo', 'neymar'],
    "age": [38,40,32]
}
df  = pd.DataFrame(data, index=[1,2,3])
print(df.shape)

# shape - series
print("shape-series")
s = pd.Series(['shaheer','messi','ronaldo'], index=[1,2,3])
print(s.shape)


# index function in series and dataframe
# index in series
print("index in series")
s = pd.Series(['shaheer','messi','ronaldo'])
print(s.index)

# index in dataframe
print("index in data frame")
data = {
    "name": ['messi', 'ronaldo', 'neymar'],
    "age": [38,40,32]
}
df = pd.DataFrame(data)
print(df)
print(df.index)


# column function
# column attribute in pandas used to get the column names of a data frame
# it helps for :
#                 1- view all column names
#                 2- rename column
#                 3- add or rearrange columns


# example
# 1- view column names
data = {
    "name": ['messi','ronaldo', 'neymar'],
    "age": [38,40,32],
    "club": ["inter miami",'al-nassr','santos']
}
df = pd.DataFrame(data)
print(df,df.columns)

# 2- rename columns
# we can only change col names not it's value
print("rename the columns")
data = {
    "name": ['messi','ronaldo', 'neymar'],
    "age": [38,40,32],
    "club": ["inter miami",'al-nassr','santos']
}
df = pd.DataFrame(data)
df.columns=['full name', 'years old', 'team']
print(df)


# codes:
# create a series from a python list
print("create a series from python list")

s = ([10,20,30,40,50])
series=pd.Series(s, index=[1,2,3,4,5])
print(series)

# create a dataframe from dictionary of list
data = {
    "name": ['messi','ronaldo', 'neymar'],
    "age": [38,40,32],
    "club": ['inter miami','al-nassr','santos']
}
df = pd.DataFrame(data,index=[1,2,3])
print(df)

# display dataframe shape and columns
data = {
    "name": ['messi','ronaldo', 'neymar'],
    "age": [38,40,32],
    "club": ['inter miami','al-nassr','santos']
}
df = pd.DataFrame(data,index=[1,2,3])
print(df)
print("dataframe shape: ",df.shape)
print("dataframe columns: ",df.columns)
