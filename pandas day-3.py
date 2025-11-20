import numpy as np
import pandas as pd

from pandas import isnull
from pandas.core.algorithms import duplicated

# DATA CLEANING IN PANDAS

# Data cleaning is the process of detecting , correcting , or removing the incorrect ,incomplete data from a data set to improve the quality for analysis

# common data cleaning method in pandas
# 1- handling missing data
# 2- removing missing data
# 3- filling missing data
# 4- removing duplicates
# 5- rename or replace data


# 1- handling missing data
print("handling the missing data")
# you can identify missing values using isnull and isna functions.
#
# check for missing values

data = {
    "name": ['messi','ronaldo',None,'neymar',None,],
    'age': [22,None,56,None,45]
}
df = pd.DataFrame(data)                                # if a value is null it shows true
print(df.isnull())

# to check the size of null value
print("check the size of null value")
print(df.isnull().sum())                                # it shows how many values are null


# 2- removing missing data
print("removing the missing data")
# if missing values are not useful , you can drop them by using dropna function
#
data = {
    "name": ['messi','ronaldo',None,'neymar',None,],
    'age': [22,None,56,None,45]
}
df = pd.DataFrame(data)

print(df.dropna())                  # removes row with missing values
print(df.dropna(axis=1))            # removes entire column with missing values
print(df.dropna(how='all'))         # removes row where all values are null
print(df.dropna(thresh=2))          # keep rows with at least 2 non-null values

# 3- filling missing data
print("filling the missing data")
# if missing values are important , fill them with appropriate values

data = {
    "name": ['messi','ronaldo',None,'neymar',None,],
    'age': [22,None,56,None,45]
}
df = pd.DataFrame(data)
# print(df.fillna(0))                 # replace null value with zero
# print(df.fillna(df['age'].mean(),inplace=True))         # replace null value with mean value
# print(df.fillna(df['age'].median(), inplace=True))
# df["age"]=df["age"].fillna(method='bfill')
# print(df)

# ffill and bfiil

print("ffill")
print(df.ffill())             # fill with previous values

print("bfill")
print(df.bfill())             # fill with next value


# 4-removing duplicates
# duplicate rows can create errors or bias so we can remove the duplicated rows

# data = {
#     "name": ['messi','ronaldo',None,'neymar',None,],
#     'age': [22,None,56,None,45]
# }
# df = pd.DataFrame(data)
# print(df.fillna(0))
# print(df.drop_duplicates(inplace=True))             # we create a duplicated values for null values
#
# # to check the duplicates
# print(df.duplicated())
#
#
# # 5- rename or replace data
# # to fix inconsistent or misspelled entries:
# data = {
#     "name": ['messi','ronaldo',None,'neymar',None,],
#     'age': [22,None,56,None,45]
# }
# df = pd.DataFrame(data)
# df["name"].replace({'messi':'Messi','ronaldo':'Ronaldo'}, inplace=True)      # changed age 22 into 25 and 45 into 30
# print(df)
# #
# # # to rename columns:
# #
# df2= df.rename(columns={"name":'full_name','age':'years_old'}, inplace=True)
# print(df2)
#
#
# # 6-CHANGING DATA TYPES
# # Sometimes columns are not in the correct data type (e.g., numbers stored as strings).
#
# data = {
#     "name": ['messi','ronaldo',None,'neymar',None,],
#     'age': [22,None,56,None,45]
# }
# df = pd.DataFrame(data)
# df1= df['age'].astype(float)
# print(df1)

# questions
# 1- create a data frame with some missing values

data ={
    'name':['messi',None, 'ronaldo',None,'neymar', None],
    'age':[22,None,56,None,45,None]
}
df = pd.DataFrame(data)
print(df)


# 2- drop rows with missing values

data ={
    'name':['messi',None, 'ronaldo',None,'neymar', None],
    'age':[22,None,56,None,45,None]
}
df = pd.DataFrame(data)
print('original array: \n',df)

df2=df.dropna()
print('dropped df:\n ',df2)


# 3- filling missing values with mean and median

data ={
    'name':['messi',None, 'ronaldo',None,'neymar', None],
    'age':[22,None,56,None,45,None]
}
df = pd.DataFrame(data)
# filling with median values
print('df with none values:\n',df)
df.fillna(df['age'].median(),inplace=True)
print("df after replace with meadian values: \n",df)

# filling with mean values
data ={

    'name':['messi',None, 'ronaldo',None,'neymar', None],
    'age':[22,None,56,None,45,None]
}
df = pd.DataFrame(data)
df.fillna(df['age'].mean(),inplace=True)
print('df after replace with mean value: \n',df)


