import numpy as np
import pandas as pd

data={
    'name':['john','isak','mathew','rocky'],
    'age':[20,30,40,50]
}
df=pd.DataFrame(data)
print(df)

data={
    'name':['john','messi','isak','rocky','ronaldo'],
    'age':[20,None,30,40,None]
}
df=pd.DataFrame(data)
print(df.fillna(0))
print(df.drop_duplicates())
