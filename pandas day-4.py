from xml.dom.minidom import ProcessingInstruction

import pandas as pd
import numpy as np
from numpy.testing.print_coercion_tables import print_new_cast_table

# SORTING IN PANDAS

# Sorting helps to arrange data in ascending or descending order

# sort_values()
# usd to sort dataframe based on the values of one or more columns

# example
data = {
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[28,26,24,22],
    'salary':[100,120,40,50]
}
df = pd.DataFrame(data)

print("ascending order: ")
print(df.sort_values(by='age'))                 # sort by ascending order

print("descending order: ")
print(df.sort_values(by='salary', ascending=False))     # sort by descending order


# mathematical or statistical functions in pandas
# panda's also allows statistical functions like sum mean median st-deviation info, ,ax,min,count, describe etc...


data = {
    'name':['messi','ronaldo','neymar','suarez','bale'],
    'age':[28,26,24,22,22],
    'salary':[100,120,40,50,50]
}
df = pd.DataFrame(data)

print("sum: ")
print(df['salary'].sum())

print("mean : ")
print(df['age'].mean())

print("describe-statistical summary: ")
print(df.describe())

print("min & max: ")
print(df['age'].min())
print(df['age'].max())

print("median: ")
print(df['salary'].median())

print("st-deviation: ")
print(df['salary'].std())

print("info: ")
print(df.info())

# some other statistical methods

# mode, count, var, corr, cov, quantile, idxmax, idxmin

print("mode: ")                   # returns the most frequent value
print(df['age'].mode())

print('count: ')                    # count the num of non null values
print(df.count())

print("var: ")                      # find the variance
print(df['salary'].var())

print("corr: ")                     # show correlation b/w numerical columns

data = {
    'age': [28, 26, 24, 22],
    'salary': [100, 120, 40, 50]
}
df = pd.DataFrame(data)
print(df.corr())

print("cov: ")                      # shows the covariance
print(df.cov())

print('quantile:')                  # find the value at specific %
print(df['salary'].quantile())

print("idxmax: ")                   # find the index of the min value
print(df['salary'].idxmax())

print("idxmin: ")                   # find the index of the min value
print(df['age'].idxmin())

print("info")
print(df['age'].info())


# QUESTIONS
# sort a dataframe by age
data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[28,26,55,10]
}
df=pd.DataFrame(data)
print("sorting by age: ")
print(df.sort_values(by='age'))


# calculate column wise sum
data= {
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[28,34,20,55],
    'salary':[400,300,200,100]
}
df=pd.DataFrame(data)
print(df.sum(axis=0))


# Get descriptive statistics using describe()
data={
    'name':['messi','ronaldo','neymar','suarez'],
    'age':[[22,24,26,28]]
}
print(df.describe())
