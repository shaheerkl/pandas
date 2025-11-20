from xml.dom.minidom import ProcessingInstruction

import numpy as np
import pandas as pd


# DAY ONE TASKS

# 1-Create a series of number 1-10

s= pd.Series([1,2,3,4,5,6,7,8,9,10])
print(s)

# 2- create dataframe with two columns : name,age

data = {
    "name": ['messi','ronaldo', ' neymar'],
    "age": [38,40,32]
}
df = pd.DataFrame(data)
print(df)

# 3-Convert a NumPy array into a DataFrame
print("Convert a NumPy array into a DataFrame")
arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
df = pd.DataFrame(arr)
print(df)


# 3-Rename the columns of a DataFrame.
print("Rename the columns of a DataFrame.")
data = {
    "name": ['messi','ronaldo', ' neymar'],
    "age": [38,40,32],
    "club": ['inter miami','al-nassr','santos']
}
df = pd.DataFrame(data)
df.columns=['full name', 'years old', 'team']
print(df)


# 4-Add a new column to a DataFrame that calculates the square of another column
print("Add a new column to a DataFrame that calculates the square of another column")

data={
    "numbers":[2,4,8,10]
}
df=pd.DataFrame(data)

# adding new column
df['square']=df['numbers']**2
print(df)

 